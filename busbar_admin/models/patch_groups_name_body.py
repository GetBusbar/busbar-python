from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.patch_groups_name_body_clear_item import PatchGroupsNameBodyClearItem
from ..types import UNSET, Unset, to_standard_json

if TYPE_CHECKING:
    from ..models.config_input_child_default import ConfigInputChildDefault
    from ..models.config_input_limit_type_0 import ConfigInputLimitType0
    from ..models.config_input_limit_type_1 import ConfigInputLimitType1
    from ..models.config_input_limit_type_2 import ConfigInputLimitType2
    from ..models.config_input_limit_type_3 import ConfigInputLimitType3
    from ..models.config_input_limit_type_4 import ConfigInputLimitType4
    from ..models.config_input_limit_type_5 import ConfigInputLimitType5
    from ..models.config_input_limit_type_6 import ConfigInputLimitType6
    from ..models.config_input_limit_type_7 import ConfigInputLimitType7
    from ..models.config_input_limit_type_8 import ConfigInputLimitType8
    from ..models.config_input_limit_type_9 import ConfigInputLimitType9
    from ..models.config_input_limit_type_10 import ConfigInputLimitType10
    from ..models.config_input_limit_type_11 import ConfigInputLimitType11
    from ..models.config_input_limit_type_12 import ConfigInputLimitType12
    from ..models.config_input_limit_type_13 import ConfigInputLimitType13
    from ..models.config_input_limit_type_14 import ConfigInputLimitType14
    from ..models.config_input_limit_type_15 import ConfigInputLimitType15
    from ..models.config_input_limit_type_16 import ConfigInputLimitType16
    from ..models.config_input_limit_type_17 import ConfigInputLimitType17
    from ..models.config_input_limit_type_18 import ConfigInputLimitType18
    from ..models.config_input_limit_type_19 import ConfigInputLimitType19
    from ..models.config_input_limit_type_20 import ConfigInputLimitType20
    from ..models.config_input_limit_type_21 import ConfigInputLimitType21
    from ..models.config_input_limit_type_22 import ConfigInputLimitType22
    from ..models.config_input_limit_type_23 import ConfigInputLimitType23
    from ..models.config_input_limit_type_24 import ConfigInputLimitType24
    from ..models.config_input_limit_type_25 import ConfigInputLimitType25
    from ..models.config_input_limit_type_26 import ConfigInputLimitType26
    from ..models.config_input_limit_type_27 import ConfigInputLimitType27
    from ..models.config_input_limit_type_28 import ConfigInputLimitType28
    from ..models.config_input_limit_type_29 import ConfigInputLimitType29
    from ..models.config_input_limit_type_30 import ConfigInputLimitType30
    from ..models.config_input_limit_type_31 import ConfigInputLimitType31
    from ..models.config_input_limit_type_32 import ConfigInputLimitType32
    from ..models.config_input_limit_type_33 import ConfigInputLimitType33
    from ..models.config_input_limit_type_34 import ConfigInputLimitType34
    from ..models.config_input_limit_type_35 import ConfigInputLimitType35
    from ..models.config_input_limit_type_36 import ConfigInputLimitType36
    from ..models.config_input_limit_type_37 import ConfigInputLimitType37
    from ..models.config_input_limit_type_38 import ConfigInputLimitType38
    from ..models.config_input_limit_type_39 import ConfigInputLimitType39
    from ..models.config_input_limit_type_40 import ConfigInputLimitType40
    from ..models.config_input_limit_type_41 import ConfigInputLimitType41
    from ..models.config_input_limit_type_42 import ConfigInputLimitType42
    from ..models.config_input_limit_type_43 import ConfigInputLimitType43
    from ..models.config_input_limit_type_44 import ConfigInputLimitType44
    from ..models.config_input_limit_type_45 import ConfigInputLimitType45
    from ..models.config_input_limit_type_46 import ConfigInputLimitType46
    from ..models.config_input_limit_type_47 import ConfigInputLimitType47
    from ..models.config_input_limit_type_48 import ConfigInputLimitType48
    from ..models.config_input_limit_type_49 import ConfigInputLimitType49
    from ..models.config_input_limit_type_50 import ConfigInputLimitType50
    from ..models.config_input_limit_type_51 import ConfigInputLimitType51
    from ..models.config_input_limit_type_52 import ConfigInputLimitType52
    from ..models.config_input_limit_type_53 import ConfigInputLimitType53
    from ..models.config_input_limit_type_54 import ConfigInputLimitType54
    from ..models.config_input_limit_type_55 import ConfigInputLimitType55
    from ..models.config_input_limit_type_56 import ConfigInputLimitType56
    from ..models.config_input_limit_type_57 import ConfigInputLimitType57
    from ..models.config_input_limit_type_58 import ConfigInputLimitType58
    from ..models.config_input_limit_type_59 import ConfigInputLimitType59
    from ..models.config_input_limit_type_60 import ConfigInputLimitType60
    from ..models.config_input_limit_type_61 import ConfigInputLimitType61
    from ..models.config_input_limit_type_62 import ConfigInputLimitType62
    from ..models.config_input_limit_type_63 import ConfigInputLimitType63
    from ..models.config_input_limit_type_64 import ConfigInputLimitType64
    from ..models.config_input_limit_type_65 import ConfigInputLimitType65
    from ..models.config_input_limit_type_66 import ConfigInputLimitType66
    from ..models.config_input_limit_type_67 import ConfigInputLimitType67


T = TypeVar("T", bound="PatchGroupsNameBody")


def _parse_child_default(data: object) -> ConfigInputChildDefault | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict):
            child_default_type_0 = ConfigInputChildDefault.from_dict(data)

            return child_default_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for child_default") from _last_err
    raise ValueError("Invalid value for child_default")


def _parse_enabled(data: object) -> bool | None | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, bool)):
        raise TypeError("Invalid value for enabled")
    return cast("bool | None | Unset", data)


def _parse_limits_type_0_item(
    data: object,
) -> (
    ConfigInputLimitType0
    | ConfigInputLimitType1
    | ConfigInputLimitType10
    | ConfigInputLimitType11
    | ConfigInputLimitType12
    | ConfigInputLimitType13
    | ConfigInputLimitType14
    | ConfigInputLimitType15
    | ConfigInputLimitType16
    | ConfigInputLimitType17
    | ConfigInputLimitType18
    | ConfigInputLimitType19
    | ConfigInputLimitType2
    | ConfigInputLimitType20
    | ConfigInputLimitType21
    | ConfigInputLimitType22
    | ConfigInputLimitType23
    | ConfigInputLimitType24
    | ConfigInputLimitType25
    | ConfigInputLimitType26
    | ConfigInputLimitType27
    | ConfigInputLimitType28
    | ConfigInputLimitType29
    | ConfigInputLimitType3
    | ConfigInputLimitType30
    | ConfigInputLimitType31
    | ConfigInputLimitType32
    | ConfigInputLimitType33
    | ConfigInputLimitType34
    | ConfigInputLimitType35
    | ConfigInputLimitType36
    | ConfigInputLimitType37
    | ConfigInputLimitType38
    | ConfigInputLimitType39
    | ConfigInputLimitType4
    | ConfigInputLimitType40
    | ConfigInputLimitType41
    | ConfigInputLimitType42
    | ConfigInputLimitType43
    | ConfigInputLimitType44
    | ConfigInputLimitType45
    | ConfigInputLimitType46
    | ConfigInputLimitType47
    | ConfigInputLimitType48
    | ConfigInputLimitType49
    | ConfigInputLimitType5
    | ConfigInputLimitType50
    | ConfigInputLimitType51
    | ConfigInputLimitType52
    | ConfigInputLimitType53
    | ConfigInputLimitType54
    | ConfigInputLimitType55
    | ConfigInputLimitType56
    | ConfigInputLimitType57
    | ConfigInputLimitType58
    | ConfigInputLimitType59
    | ConfigInputLimitType6
    | ConfigInputLimitType60
    | ConfigInputLimitType61
    | ConfigInputLimitType62
    | ConfigInputLimitType63
    | ConfigInputLimitType64
    | ConfigInputLimitType65
    | ConfigInputLimitType66
    | ConfigInputLimitType67
    | ConfigInputLimitType7
    | ConfigInputLimitType8
    | ConfigInputLimitType9
):
    _last_err: Exception | None = None
    try:
        if isinstance(data, dict) and "requests" in data and "per" in data:
            componentsschemas_config_input_limit_type_0 = ConfigInputLimitType0.from_dict(data)

            return componentsschemas_config_input_limit_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_1 = ConfigInputLimitType1.from_dict(data)

            return componentsschemas_config_input_limit_type_1
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "decision" in data and "per" in data:
            componentsschemas_config_input_limit_type_2 = ConfigInputLimitType2.from_dict(data)

            return componentsschemas_config_input_limit_type_2
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "request" in data and "per" in data:
            componentsschemas_config_input_limit_type_3 = ConfigInputLimitType3.from_dict(data)

            return componentsschemas_config_input_limit_type_3
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_4 = ConfigInputLimitType4.from_dict(data)

            return componentsschemas_config_input_limit_type_4
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "output_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_5 = ConfigInputLimitType5.from_dict(data)

            return componentsschemas_config_input_limit_type_5
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "input" in data and "per" in data:
            componentsschemas_config_input_limit_type_6 = ConfigInputLimitType6.from_dict(data)

            return componentsschemas_config_input_limit_type_6
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "output" in data and "per" in data:
            componentsschemas_config_input_limit_type_7 = ConfigInputLimitType7.from_dict(data)

            return componentsschemas_config_input_limit_type_7
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "cache_read" in data and "per" in data:
            componentsschemas_config_input_limit_type_8 = ConfigInputLimitType8.from_dict(data)

            return componentsschemas_config_input_limit_type_8
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "cache_write" in data and "per" in data:
            componentsschemas_config_input_limit_type_9 = ConfigInputLimitType9.from_dict(data)

            return componentsschemas_config_input_limit_type_9
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "search_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_10 = ConfigInputLimitType10.from_dict(data)

            return componentsschemas_config_input_limit_type_10
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "classifications" in data and "per" in data:
            componentsschemas_config_input_limit_type_11 = ConfigInputLimitType11.from_dict(data)

            return componentsschemas_config_input_limit_type_11
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "web_fetch_requests" in data and "per" in data:
            componentsschemas_config_input_limit_type_12 = ConfigInputLimitType12.from_dict(data)

            return componentsschemas_config_input_limit_type_12
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "unitemized_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_13 = ConfigInputLimitType13.from_dict(data)

            return componentsschemas_config_input_limit_type_13
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "images" in data and "per" in data:
            componentsschemas_config_input_limit_type_14 = ConfigInputLimitType14.from_dict(data)

            return componentsschemas_config_input_limit_type_14
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "audio_ms" in data and "per" in data:
            componentsschemas_config_input_limit_type_15 = ConfigInputLimitType15.from_dict(data)

            return componentsschemas_config_input_limit_type_15
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_automated_reasoning_policies" in data and "per" in data:
            componentsschemas_config_input_limit_type_16 = ConfigInputLimitType16.from_dict(data)

            return componentsschemas_config_input_limit_type_16
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_automated_reasoning_policy_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_17 = ConfigInputLimitType17.from_dict(data)

            return componentsschemas_config_input_limit_type_17
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_content_policy_image_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_18 = ConfigInputLimitType18.from_dict(data)

            return componentsschemas_config_input_limit_type_18
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_content_policy_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_19 = ConfigInputLimitType19.from_dict(data)

            return componentsschemas_config_input_limit_type_19
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_contextual_grounding_policy_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_20 = ConfigInputLimitType20.from_dict(data)

            return componentsschemas_config_input_limit_type_20
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_sensitive_information_policy_free_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_21 = ConfigInputLimitType21.from_dict(data)

            return componentsschemas_config_input_limit_type_21
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_sensitive_information_policy_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_22 = ConfigInputLimitType22.from_dict(data)

            return componentsschemas_config_input_limit_type_22
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_topic_policy_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_23 = ConfigInputLimitType23.from_dict(data)

            return componentsschemas_config_input_limit_type_23
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "guardrail_word_policy_units" in data and "per" in data:
            componentsschemas_config_input_limit_type_24 = ConfigInputLimitType24.from_dict(data)

            return componentsschemas_config_input_limit_type_24
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "cache_write_30m" in data and "per" in data:
            componentsschemas_config_input_limit_type_25 = ConfigInputLimitType25.from_dict(data)

            return componentsschemas_config_input_limit_type_25
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "cache_write_12h" in data and "per" in data:
            componentsschemas_config_input_limit_type_26 = ConfigInputLimitType26.from_dict(data)

            return componentsschemas_config_input_limit_type_26
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "code_execution_requests" in data and "per" in data:
            componentsschemas_config_input_limit_type_27 = ConfigInputLimitType27.from_dict(data)

            return componentsschemas_config_input_limit_type_27
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_uncached_text_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_28 = ConfigInputLimitType28.from_dict(data)

            return componentsschemas_config_input_limit_type_28
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_cached_text_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_29 = ConfigInputLimitType29.from_dict(data)

            return componentsschemas_config_input_limit_type_29
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_text_input_cache_unknown_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_30 = ConfigInputLimitType30.from_dict(data)

            return componentsschemas_config_input_limit_type_30
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_uncached_image_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_31 = ConfigInputLimitType31.from_dict(data)

            return componentsschemas_config_input_limit_type_31
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_cached_image_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_32 = ConfigInputLimitType32.from_dict(data)

            return componentsschemas_config_input_limit_type_32
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_image_input_cache_unknown_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_33 = ConfigInputLimitType33.from_dict(data)

            return componentsschemas_config_input_limit_type_33
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_uncached_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_34 = ConfigInputLimitType34.from_dict(data)

            return componentsschemas_config_input_limit_type_34
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_cached_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_35 = ConfigInputLimitType35.from_dict(data)

            return componentsschemas_config_input_limit_type_35
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_input_cache_unknown_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_36 = ConfigInputLimitType36.from_dict(data)

            return componentsschemas_config_input_limit_type_36
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_text_output_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_37 = ConfigInputLimitType37.from_dict(data)

            return componentsschemas_config_input_limit_type_37
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_image_output_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_38 = ConfigInputLimitType38.from_dict(data)

            return componentsschemas_config_input_limit_type_38
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tool_output_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_39 = ConfigInputLimitType39.from_dict(data)

            return componentsschemas_config_input_limit_type_39
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_generation_completed_calls" in data and "per" in data:
            componentsschemas_config_input_limit_type_40 = ConfigInputLimitType40.from_dict(data)

            return componentsschemas_config_input_limit_type_40
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "code_interpreter_completed_calls" in data and "per" in data:
            componentsschemas_config_input_limit_type_41 = ConfigInputLimitType41.from_dict(data)

            return componentsschemas_config_input_limit_type_41
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "hosted_shell_completed_calls" in data and "per" in data:
            componentsschemas_config_input_limit_type_42 = ConfigInputLimitType42.from_dict(data)

            return componentsschemas_config_input_limit_type_42
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "characters" in data and "per" in data:
            componentsschemas_config_input_limit_type_43 = ConfigInputLimitType43.from_dict(data)

            return componentsschemas_config_input_limit_type_43
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "tool_use_prompt_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_44 = ConfigInputLimitType44.from_dict(data)

            return componentsschemas_config_input_limit_type_44
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "interactions_flex_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_45 = ConfigInputLimitType45.from_dict(data)

            return componentsschemas_config_input_limit_type_45
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "interactions_flex_output_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_46 = ConfigInputLimitType46.from_dict(data)

            return componentsschemas_config_input_limit_type_46
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "interactions_flex_cache_read_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_47 = ConfigInputLimitType47.from_dict(data)

            return componentsschemas_config_input_limit_type_47
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "interactions_priority_input_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_48 = ConfigInputLimitType48.from_dict(data)

            return componentsschemas_config_input_limit_type_48
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "interactions_priority_output_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_49 = ConfigInputLimitType49.from_dict(data)

            return componentsschemas_config_input_limit_type_49
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "interactions_priority_cache_read_tokens" in data and "per" in data:
            componentsschemas_config_input_limit_type_50 = ConfigInputLimitType50.from_dict(data)

            return componentsschemas_config_input_limit_type_50
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "per_request" in data and "per" in data:
            componentsschemas_config_input_limit_type_51 = ConfigInputLimitType51.from_dict(data)

            return componentsschemas_config_input_limit_type_51
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "tool_calls" in data and "per" in data:
            componentsschemas_config_input_limit_type_52 = ConfigInputLimitType52.from_dict(data)

            return componentsschemas_config_input_limit_type_52
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "bytes" in data and "per" in data:
            componentsschemas_config_input_limit_type_53 = ConfigInputLimitType53.from_dict(data)

            return componentsschemas_config_input_limit_type_53
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "audio_tokens_in" in data and "per" in data:
            componentsschemas_config_input_limit_type_54 = ConfigInputLimitType54.from_dict(data)

            return componentsschemas_config_input_limit_type_54
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "audio_tokens_out" in data and "per" in data:
            componentsschemas_config_input_limit_type_55 = ConfigInputLimitType55.from_dict(data)

            return componentsschemas_config_input_limit_type_55
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "text_tokens_in" in data and "per" in data:
            componentsschemas_config_input_limit_type_56 = ConfigInputLimitType56.from_dict(data)

            return componentsschemas_config_input_limit_type_56
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "text_tokens_out" in data and "per" in data:
            componentsschemas_config_input_limit_type_57 = ConfigInputLimitType57.from_dict(data)

            return componentsschemas_config_input_limit_type_57
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "audio_seconds_in" in data and "per" in data:
            componentsschemas_config_input_limit_type_58 = ConfigInputLimitType58.from_dict(data)

            return componentsschemas_config_input_limit_type_58
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "image_tokens_in" in data and "per" in data:
            componentsschemas_config_input_limit_type_59 = ConfigInputLimitType59.from_dict(data)

            return componentsschemas_config_input_limit_type_59
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "video_tokens_in" in data and "per" in data:
            componentsschemas_config_input_limit_type_60 = ConfigInputLimitType60.from_dict(data)

            return componentsschemas_config_input_limit_type_60
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "per_session" in data and "per" in data:
            componentsschemas_config_input_limit_type_61 = ConfigInputLimitType61.from_dict(data)

            return componentsschemas_config_input_limit_type_61
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "session_ms" in data and "per" in data:
            componentsschemas_config_input_limit_type_62 = ConfigInputLimitType62.from_dict(data)

            return componentsschemas_config_input_limit_type_62
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "a2a.request_bytes" in data and "per" in data:
            componentsschemas_config_input_limit_type_63 = ConfigInputLimitType63.from_dict(data)

            return componentsschemas_config_input_limit_type_63
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "a2a.response_bytes" in data and "per" in data:
            componentsschemas_config_input_limit_type_64 = ConfigInputLimitType64.from_dict(data)

            return componentsschemas_config_input_limit_type_64
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "tasks" in data and "per" in data:
            componentsschemas_config_input_limit_type_65 = ConfigInputLimitType65.from_dict(data)

            return componentsschemas_config_input_limit_type_65
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "budget" in data and "per" in data:
            componentsschemas_config_input_limit_type_66 = ConfigInputLimitType66.from_dict(data)

            return componentsschemas_config_input_limit_type_66
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    try:
        if isinstance(data, dict) and "concurrent" in data:
            componentsschemas_config_input_limit_type_67 = ConfigInputLimitType67.from_dict(data)

            return componentsschemas_config_input_limit_type_67
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for limits_type_0_item") from _last_err
    raise ValueError("Invalid value for limits_type_0_item")


def _parse_limits(
    data: object,
) -> (
    list[
        ConfigInputLimitType0
        | ConfigInputLimitType1
        | ConfigInputLimitType10
        | ConfigInputLimitType11
        | ConfigInputLimitType12
        | ConfigInputLimitType13
        | ConfigInputLimitType14
        | ConfigInputLimitType15
        | ConfigInputLimitType16
        | ConfigInputLimitType17
        | ConfigInputLimitType18
        | ConfigInputLimitType19
        | ConfigInputLimitType2
        | ConfigInputLimitType20
        | ConfigInputLimitType21
        | ConfigInputLimitType22
        | ConfigInputLimitType23
        | ConfigInputLimitType24
        | ConfigInputLimitType25
        | ConfigInputLimitType26
        | ConfigInputLimitType27
        | ConfigInputLimitType28
        | ConfigInputLimitType29
        | ConfigInputLimitType3
        | ConfigInputLimitType30
        | ConfigInputLimitType31
        | ConfigInputLimitType32
        | ConfigInputLimitType33
        | ConfigInputLimitType34
        | ConfigInputLimitType35
        | ConfigInputLimitType36
        | ConfigInputLimitType37
        | ConfigInputLimitType38
        | ConfigInputLimitType39
        | ConfigInputLimitType4
        | ConfigInputLimitType40
        | ConfigInputLimitType41
        | ConfigInputLimitType42
        | ConfigInputLimitType43
        | ConfigInputLimitType44
        | ConfigInputLimitType45
        | ConfigInputLimitType46
        | ConfigInputLimitType47
        | ConfigInputLimitType48
        | ConfigInputLimitType49
        | ConfigInputLimitType5
        | ConfigInputLimitType50
        | ConfigInputLimitType51
        | ConfigInputLimitType52
        | ConfigInputLimitType53
        | ConfigInputLimitType54
        | ConfigInputLimitType55
        | ConfigInputLimitType56
        | ConfigInputLimitType57
        | ConfigInputLimitType58
        | ConfigInputLimitType59
        | ConfigInputLimitType6
        | ConfigInputLimitType60
        | ConfigInputLimitType61
        | ConfigInputLimitType62
        | ConfigInputLimitType63
        | ConfigInputLimitType64
        | ConfigInputLimitType65
        | ConfigInputLimitType66
        | ConfigInputLimitType67
        | ConfigInputLimitType7
        | ConfigInputLimitType8
        | ConfigInputLimitType9
    ]
    | None
    | Unset
):
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    _last_err: Exception | None = None
    try:
        if isinstance(data, list):
            _limits_type_0 = data
            if not isinstance(_limits_type_0, list):
                raise TypeError("Expected a list for limits_type_0")
            limits_type_0 = []
            for limits_type_0_item_data in _limits_type_0:
                limits_type_0_item = _parse_limits_type_0_item(limits_type_0_item_data)

                limits_type_0.append(limits_type_0_item)

            return limits_type_0
    except (TypeError, ValueError, AttributeError, KeyError) as exc:
        _last_err = exc
    if _last_err is not None:
        raise ValueError("Invalid value for limits") from _last_err
    raise ValueError("Invalid value for limits")


def _parse_parent(data: object) -> None | str | Unset:
    if data is None:
        return data
    if isinstance(data, Unset):
        return data
    if not (isinstance(data, str)):
        raise TypeError("Invalid value for parent")
    return cast("None | str | Unset", data)


@_attrs_define(repr=False)
class PatchGroupsNameBody:
    """Omitted and null legacy fields preserve their current value. Non-null limits and child_default replace the entire
    value. clear explicitly removes parent or child_default; do not also set that field. An empty child_default is a
    present empty template, not removal.

        Attributes:
            child_default (ConfigInputChildDefault | None | Unset):
            clear (list[PatchGroupsNameBodyClearItem] | Unset):
            enabled (bool | None | Unset):
            limits (list[ConfigInputLimitType0 | ConfigInputLimitType1 | ConfigInputLimitType10 | ConfigInputLimitType11 |
                ConfigInputLimitType12 | ConfigInputLimitType13 | ConfigInputLimitType14 | ConfigInputLimitType15 |
                ConfigInputLimitType16 | ConfigInputLimitType17 | ConfigInputLimitType18 | ConfigInputLimitType19 |
                ConfigInputLimitType2 | ConfigInputLimitType20 | ConfigInputLimitType21 | ConfigInputLimitType22 |
                ConfigInputLimitType23 | ConfigInputLimitType24 | ConfigInputLimitType25 | ConfigInputLimitType26 |
                ConfigInputLimitType27 | ConfigInputLimitType28 | ConfigInputLimitType29 | ConfigInputLimitType3 |
                ConfigInputLimitType30 | ConfigInputLimitType31 | ConfigInputLimitType32 | ConfigInputLimitType33 |
                ConfigInputLimitType34 | ConfigInputLimitType35 | ConfigInputLimitType36 | ConfigInputLimitType37 |
                ConfigInputLimitType38 | ConfigInputLimitType39 | ConfigInputLimitType4 | ConfigInputLimitType40 |
                ConfigInputLimitType41 | ConfigInputLimitType42 | ConfigInputLimitType43 | ConfigInputLimitType44 |
                ConfigInputLimitType45 | ConfigInputLimitType46 | ConfigInputLimitType47 | ConfigInputLimitType48 |
                ConfigInputLimitType49 | ConfigInputLimitType5 | ConfigInputLimitType50 | ConfigInputLimitType51 |
                ConfigInputLimitType52 | ConfigInputLimitType53 | ConfigInputLimitType54 | ConfigInputLimitType55 |
                ConfigInputLimitType56 | ConfigInputLimitType57 | ConfigInputLimitType58 | ConfigInputLimitType59 |
                ConfigInputLimitType6 | ConfigInputLimitType60 | ConfigInputLimitType61 | ConfigInputLimitType62 |
                ConfigInputLimitType63 | ConfigInputLimitType64 | ConfigInputLimitType65 | ConfigInputLimitType66 |
                ConfigInputLimitType67 | ConfigInputLimitType7 | ConfigInputLimitType8 | ConfigInputLimitType9] | None | Unset):
            parent (None | str | Unset):
    """

    child_default: ConfigInputChildDefault | None | Unset = UNSET

    clear: list[PatchGroupsNameBodyClearItem] | Unset = UNSET

    enabled: bool | None | Unset = UNSET

    limits: (
        list[
            ConfigInputLimitType0
            | ConfigInputLimitType1
            | ConfigInputLimitType10
            | ConfigInputLimitType11
            | ConfigInputLimitType12
            | ConfigInputLimitType13
            | ConfigInputLimitType14
            | ConfigInputLimitType15
            | ConfigInputLimitType16
            | ConfigInputLimitType17
            | ConfigInputLimitType18
            | ConfigInputLimitType19
            | ConfigInputLimitType2
            | ConfigInputLimitType20
            | ConfigInputLimitType21
            | ConfigInputLimitType22
            | ConfigInputLimitType23
            | ConfigInputLimitType24
            | ConfigInputLimitType25
            | ConfigInputLimitType26
            | ConfigInputLimitType27
            | ConfigInputLimitType28
            | ConfigInputLimitType29
            | ConfigInputLimitType3
            | ConfigInputLimitType30
            | ConfigInputLimitType31
            | ConfigInputLimitType32
            | ConfigInputLimitType33
            | ConfigInputLimitType34
            | ConfigInputLimitType35
            | ConfigInputLimitType36
            | ConfigInputLimitType37
            | ConfigInputLimitType38
            | ConfigInputLimitType39
            | ConfigInputLimitType4
            | ConfigInputLimitType40
            | ConfigInputLimitType41
            | ConfigInputLimitType42
            | ConfigInputLimitType43
            | ConfigInputLimitType44
            | ConfigInputLimitType45
            | ConfigInputLimitType46
            | ConfigInputLimitType47
            | ConfigInputLimitType48
            | ConfigInputLimitType49
            | ConfigInputLimitType5
            | ConfigInputLimitType50
            | ConfigInputLimitType51
            | ConfigInputLimitType52
            | ConfigInputLimitType53
            | ConfigInputLimitType54
            | ConfigInputLimitType55
            | ConfigInputLimitType56
            | ConfigInputLimitType57
            | ConfigInputLimitType58
            | ConfigInputLimitType59
            | ConfigInputLimitType6
            | ConfigInputLimitType60
            | ConfigInputLimitType61
            | ConfigInputLimitType62
            | ConfigInputLimitType63
            | ConfigInputLimitType64
            | ConfigInputLimitType65
            | ConfigInputLimitType66
            | ConfigInputLimitType67
            | ConfigInputLimitType7
            | ConfigInputLimitType8
            | ConfigInputLimitType9
        ]
        | None
        | Unset
    ) = UNSET

    parent: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        child_default: dict[str, Any] | None | Unset
        if isinstance(self.child_default, Unset):
            child_default = UNSET
        elif isinstance(self.child_default, ConfigInputChildDefault):
            child_default = self.child_default.to_dict()
        else:
            child_default = self.child_default

        clear: list[str] | Unset = UNSET
        if not isinstance(self.clear, Unset):
            clear = []
            for clear_item_data in self.clear:
                clear_item = clear_item_data.value
                clear.append(clear_item)

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        limits: list[dict[str, Any]] | None | Unset
        if isinstance(self.limits, Unset):
            limits = UNSET
        elif isinstance(self.limits, list):
            limits = []
            for limits_type_0_item_data in self.limits:
                limits_type_0_item: dict[str, Any]
                if isinstance(limits_type_0_item_data, ConfigInputLimitType0):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType1):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType2):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType3):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType4):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType5):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType6):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType7):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType8):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType9):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType10):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType11):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType12):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType13):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType14):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType15):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType16):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType17):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType18):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType19):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType20):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType21):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType22):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType23):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType24):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType25):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType26):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType27):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType28):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType29):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType30):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType31):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType32):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType33):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType34):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType35):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType36):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType37):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType38):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType39):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType40):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType41):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType42):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType43):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType44):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType45):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType46):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType47):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType48):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType49):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType50):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType51):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType52):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType53):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType54):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType55):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType56):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType57):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType58):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType59):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType60):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType61):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType62):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType63):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType64):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType65):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                elif isinstance(limits_type_0_item_data, ConfigInputLimitType66):
                    limits_type_0_item = limits_type_0_item_data.to_dict()
                else:
                    limits_type_0_item = limits_type_0_item_data.to_dict()

                limits.append(limits_type_0_item)

        else:
            limits = self.limits

        parent: None | str | Unset
        if isinstance(self.parent, Unset):
            parent = UNSET
        else:
            parent = self.parent

        field_dict: dict[str, Any] = {}
        if not isinstance(child_default, Unset):
            field_dict["child_default"] = child_default
        if not isinstance(clear, Unset):
            field_dict["clear"] = clear
        if not isinstance(enabled, Unset):
            field_dict["enabled"] = enabled
        if not isinstance(limits, Unset):
            field_dict["limits"] = limits
        if not isinstance(parent, Unset):
            field_dict["parent"] = parent

        return field_dict

    def to_standard_json(self) -> dict[str, Any]:
        return to_standard_json(self.to_dict())

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        if not isinstance(src_dict, Mapping):
            raise TypeError("PatchGroupsNameBody.from_dict requires a mapping")
        d = dict(src_dict)

        child_default = _parse_child_default(d.pop("child_default", UNSET))

        _clear = d.pop("clear", UNSET)
        clear: list[PatchGroupsNameBodyClearItem] | Unset = UNSET
        if _clear is not UNSET:
            if not isinstance(_clear, list):
                raise TypeError("Expected a list for clear")
            clear = [PatchGroupsNameBodyClearItem(clear_item_data) for clear_item_data in _clear]

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        limits = _parse_limits(d.pop("limits", UNSET))

        parent = _parse_parent(d.pop("parent", UNSET))

        if d:
            raise ValueError("Unexpected fields for PatchGroupsNameBody")
        if cls is PatchGroupsNameBody:
            # Positional, in field-declaration order (the loops of the class body above): attrs'
            # __init__ then binds without keyword matching. A subclass may override __init__,
            # so it keeps the keyword call.
            patch_groups_name_body = cls(
                child_default,
                clear,
                enabled,
                limits,
                parent,
            )
        else:
            patch_groups_name_body = cls(
                child_default=child_default,
                clear=clear,
                enabled=enabled,
                limits=limits,
                parent=parent,
            )

        return patch_groups_name_body


# Model imports run once, here, after this class exists (so import cycles between models
# resolve), instead of as a function-level import on every to_dict/from_dict call.
from ..models.config_input_child_default import ConfigInputChildDefault
from ..models.config_input_limit_type_0 import ConfigInputLimitType0
from ..models.config_input_limit_type_1 import ConfigInputLimitType1
from ..models.config_input_limit_type_2 import ConfigInputLimitType2
from ..models.config_input_limit_type_3 import ConfigInputLimitType3
from ..models.config_input_limit_type_4 import ConfigInputLimitType4
from ..models.config_input_limit_type_5 import ConfigInputLimitType5
from ..models.config_input_limit_type_6 import ConfigInputLimitType6
from ..models.config_input_limit_type_7 import ConfigInputLimitType7
from ..models.config_input_limit_type_8 import ConfigInputLimitType8
from ..models.config_input_limit_type_9 import ConfigInputLimitType9
from ..models.config_input_limit_type_10 import ConfigInputLimitType10
from ..models.config_input_limit_type_11 import ConfigInputLimitType11
from ..models.config_input_limit_type_12 import ConfigInputLimitType12
from ..models.config_input_limit_type_13 import ConfigInputLimitType13
from ..models.config_input_limit_type_14 import ConfigInputLimitType14
from ..models.config_input_limit_type_15 import ConfigInputLimitType15
from ..models.config_input_limit_type_16 import ConfigInputLimitType16
from ..models.config_input_limit_type_17 import ConfigInputLimitType17
from ..models.config_input_limit_type_18 import ConfigInputLimitType18
from ..models.config_input_limit_type_19 import ConfigInputLimitType19
from ..models.config_input_limit_type_20 import ConfigInputLimitType20
from ..models.config_input_limit_type_21 import ConfigInputLimitType21
from ..models.config_input_limit_type_22 import ConfigInputLimitType22
from ..models.config_input_limit_type_23 import ConfigInputLimitType23
from ..models.config_input_limit_type_24 import ConfigInputLimitType24
from ..models.config_input_limit_type_25 import ConfigInputLimitType25
from ..models.config_input_limit_type_26 import ConfigInputLimitType26
from ..models.config_input_limit_type_27 import ConfigInputLimitType27
from ..models.config_input_limit_type_28 import ConfigInputLimitType28
from ..models.config_input_limit_type_29 import ConfigInputLimitType29
from ..models.config_input_limit_type_30 import ConfigInputLimitType30
from ..models.config_input_limit_type_31 import ConfigInputLimitType31
from ..models.config_input_limit_type_32 import ConfigInputLimitType32
from ..models.config_input_limit_type_33 import ConfigInputLimitType33
from ..models.config_input_limit_type_34 import ConfigInputLimitType34
from ..models.config_input_limit_type_35 import ConfigInputLimitType35
from ..models.config_input_limit_type_36 import ConfigInputLimitType36
from ..models.config_input_limit_type_37 import ConfigInputLimitType37
from ..models.config_input_limit_type_38 import ConfigInputLimitType38
from ..models.config_input_limit_type_39 import ConfigInputLimitType39
from ..models.config_input_limit_type_40 import ConfigInputLimitType40
from ..models.config_input_limit_type_41 import ConfigInputLimitType41
from ..models.config_input_limit_type_42 import ConfigInputLimitType42
from ..models.config_input_limit_type_43 import ConfigInputLimitType43
from ..models.config_input_limit_type_44 import ConfigInputLimitType44
from ..models.config_input_limit_type_45 import ConfigInputLimitType45
from ..models.config_input_limit_type_46 import ConfigInputLimitType46
from ..models.config_input_limit_type_47 import ConfigInputLimitType47
from ..models.config_input_limit_type_48 import ConfigInputLimitType48
from ..models.config_input_limit_type_49 import ConfigInputLimitType49
from ..models.config_input_limit_type_50 import ConfigInputLimitType50
from ..models.config_input_limit_type_51 import ConfigInputLimitType51
from ..models.config_input_limit_type_52 import ConfigInputLimitType52
from ..models.config_input_limit_type_53 import ConfigInputLimitType53
from ..models.config_input_limit_type_54 import ConfigInputLimitType54
from ..models.config_input_limit_type_55 import ConfigInputLimitType55
from ..models.config_input_limit_type_56 import ConfigInputLimitType56
from ..models.config_input_limit_type_57 import ConfigInputLimitType57
from ..models.config_input_limit_type_58 import ConfigInputLimitType58
from ..models.config_input_limit_type_59 import ConfigInputLimitType59
from ..models.config_input_limit_type_60 import ConfigInputLimitType60
from ..models.config_input_limit_type_61 import ConfigInputLimitType61
from ..models.config_input_limit_type_62 import ConfigInputLimitType62
from ..models.config_input_limit_type_63 import ConfigInputLimitType63
from ..models.config_input_limit_type_64 import ConfigInputLimitType64
from ..models.config_input_limit_type_65 import ConfigInputLimitType65
from ..models.config_input_limit_type_66 import ConfigInputLimitType66
from ..models.config_input_limit_type_67 import ConfigInputLimitType67
