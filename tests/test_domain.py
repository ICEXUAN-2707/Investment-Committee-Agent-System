import pytest
from datetime import datetime
from pydantic import ValidationError

from src.domain import MarketData, ActionType, Decision, Critique, MeetingMinutes


def test_market_data():
    data = MarketData(
        symbol="600519",
        current_price=1800.0,
        pe_ratio=25.5,
        pb_ratio=10.2,
        roe=0.28,
        revenue_growth=0.15,
        rsi=65.3,
        macd=2.1
    )
    assert data.symbol == "600519"
    assert data.current_price == 1800.0
    assert data.pe_ratio == 25.5
    assert data.pb_ratio == 10.2
    assert data.roe == 0.28
    assert data.revenue_growth == 0.15
    assert data.rsi == 65.3
    assert data.macd == 2.1


def test_market_data_with_missing_optional_fields():
    data = MarketData(
        symbol="000858",
        current_price=120.0,
        pe_ratio=18.0,
        pb_ratio=5.5,
        roe=0.20,
        revenue_growth=0.12
    )
    assert data.rsi is None
    assert data.macd is None


def test_market_data_invalid_price():
    with pytest.raises(ValidationError):
        MarketData(
            symbol="600000",
            current_price=-10.0,
            pe_ratio=15.0,
            pb_ratio=3.0,
            roe=0.10,
            revenue_growth=0.05
        )


def test_action_type_enum():
    assert ActionType.BUY.value == "BUY"
    assert ActionType.SELL.value == "SELL"
    assert ActionType.HOLD.value == "HOLD"


def test_decision():
    now = datetime.now()
    decision = Decision(
        agent_name="ValueAgent",
        action=ActionType.BUY,
        confidence=85,
        arguments=["低市盈率", "高ROE", "稳定增长"],
        timestamp=now
    )
    assert decision.agent_name == "ValueAgent"
    assert decision.action == ActionType.BUY
    assert decision.confidence == 85
    assert decision.arguments == ["低市盈率", "高ROE", "稳定增长"]
    assert decision.timestamp == now


def test_decision_confidence_validation():
    with pytest.raises(ValidationError):
        Decision(
            agent_name="TestAgent",
            action=ActionType.HOLD,
            confidence=101,
            arguments=[],
            timestamp=datetime.now()
        )
    with pytest.raises(ValidationError):
        Decision(
            agent_name="TestAgent",
            action=ActionType.HOLD,
            confidence=-1,
            arguments=[],
            timestamp=datetime.now()
        )


def test_critique():
    critique = Critique(
        source_agent="RiskAgent",
        target_agent="ValueAgent",
        content="忽略了宏观经济风险",
        severity="HIGH"
    )
    assert critique.source_agent == "RiskAgent"
    assert critique.target_agent == "ValueAgent"
    assert critique.content == "忽略了宏观经济风险"
    assert critique.severity == "HIGH"


def test_critique_invalid_severity():
    with pytest.raises(ValidationError):
        Critique(
            source_agent="AgentA",
            target_agent="AgentB",
            content="test",
            severity="INVALID"
        )


def test_meeting_minutes():
    now = datetime.now()
    decisions = [
        Decision(
            agent_name="ValueAgent",
            action=ActionType.BUY,
            confidence=80,
            arguments=["价值被低估"],
            timestamp=now
        ),
        Decision(
            agent_name="GrowthAgent",
            action=ActionType.HOLD,
            confidence=70,
            arguments=["增长放缓"],
            timestamp=now
        )
    ]
    critiques = [
        Critique(
            source_agent="RiskAgent",
            target_agent="ValueAgent",
            content="行业竞争加剧",
            severity="MEDIUM"
        )
    ]
    final_decision = Decision(
        agent_name="Committee",
        action=ActionType.HOLD,
        confidence=75,
        arguments=["综合各方意见"],
        timestamp=now
    )
    
    minutes = MeetingMinutes(
        stock_symbol="600519",
        decisions=decisions,
        critiques=critiques,
        final_decision=final_decision,
        status="SUCCESS"
    )
    
    assert minutes.stock_symbol == "600519"
    assert len(minutes.decisions) == 2
    assert len(minutes.critiques) == 1
    assert minutes.final_decision.action == ActionType.HOLD
    assert minutes.status == "SUCCESS"


def test_meeting_minutes_invalid_status():
    now = datetime.now()
    with pytest.raises(ValidationError):
        MeetingMinutes(
            stock_symbol="600000",
            decisions=[],
            critiques=[],
            final_decision=Decision(
                agent_name="Test",
                action=ActionType.HOLD,
                confidence=50,
                arguments=[],
                timestamp=now
            ),
            status="INVALID"
        )


if __name__ == "__main__":
    pytest.main