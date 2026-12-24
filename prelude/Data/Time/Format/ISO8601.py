#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1fd58084

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Data/Time/Format/ISO8601.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Format.ISO8601: ISO 8601 formats. A Format both shows and
parses; iso8601Show and iso8601ParseM use the usual one for each type, and
the functions here make the others, in extended (2024-01-05) or basic
(20240105) form:

    iso8601Show(t)                                                    # 2024-01-05T12:30:00Z
    iso8601ParseM(Day, "2024-01-05") `asTypeOf` nothing               # Just(fromGregorian(2024, 1, 5))
    formatShow(weekDateFormat(BasicFormat()), day)                    # 2024W015
    dates = intervalFormat(calendarFormat(ExtendedFormat()), durationDaysFormat)
    formatParseM(dates, "2024-01-05/P1M") `asTypeOf` nothing

Since the type to parse can't be inferred in Python, iso8601Format and
iso8601ParseM take it first.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)
import math as _math  #18 (line in Coconut source)
from fractions import Fraction as _Fraction  #19 (line in Coconut source)

from prelude.util import unalias  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import fail  #23 (line in Coconut source)
from prelude.base.num import quotRem  #24 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import toGregorian  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorianValid  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import toOrdinalDate  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import fromOrdinalDateValid  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import toWeekDate  #25 (line in Coconut source)
from prelude.Data.Time.Calendar.WeekDate import fromWeekDateValid  #34 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import _PICO  #35 (line in Coconut source)
from prelude.Data.Time.Clock import _to_pico  #35 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import makeTimeOfDayValid  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTime  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #36 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import ReadP  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import pfail  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import string  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import munch1  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import satisfy  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import option  #48 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import count  #48 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields_Format(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[str]]', 'ReadP[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __match_args__ = ('formatShowM', 'formatReadP')  #60 (line in Coconut source)
        def __new__(cls, formatShowM: '_coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[str]]', formatReadP: 'ReadP[_coconut_typevar_A_0]'):  #60 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def formatShowM(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[str]]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def formatReadP(self) -> 'ReadP[_coconut_typevar_A_0]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields_Format(_coconut.typing.NamedTuple("Format", [("formatShowM", '_coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[str]]'), ("formatReadP", 'ReadP[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class Format(_coconut_data_fields_Format[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
    """
    data Format t = MkFormat {formatShowM :: t -> Maybe String, formatReadP :: ReadP t}
    -- how to show a t, if this format can, and how to parse one
    """  #64 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('formatShowM', 'formatReadP')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        formatShowM: _coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[str]]  #60 (line in Coconut source)
        formatReadP: ReadP[_coconut_typevar_A_0]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatShowM, formatReadP,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __repr__(self) -> str:  #65 (line in Coconut source)
        return "<Format>"  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatShowM', 'formatReadP'))  #65 (line in Coconut source)

MkFormat = Format  #68 (line in Coconut source)
formatShowM = ((lambda _coconut_obj: _coconut_obj.formatShowM) if TYPE_CHECKING else _coconut.operator.attrgetter("formatShowM"))  #69 (line in Coconut source)
formatReadP = ((lambda _coconut_obj: _coconut_obj.formatReadP) if TYPE_CHECKING else _coconut.operator.attrgetter("formatReadP"))  #70 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)

def formatShow(fmt: Format[_coconut_typevar_A_1], x: _coconut_typevar_A_1) -> str:  #73 (line in Coconut source)
    """
    formatShow :: Format t -> t -> String
    -- raises ValueError if fmt can't show x
    """  #77 (line in Coconut source)
    _coconut_case_match_to_0 = fmt.formatShowM(x)  #78 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #79 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_sentinel  #79 (line in Coconut source)
        text = _coconut_sentinel  #79 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #79 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #79 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_0[0]  #79 (line in Coconut source)
            _coconut_case_match_check_0 = True  #79 (line in Coconut source)
    if _coconut_case_match_check_0:  #79 (line in Coconut source)
        text = _coconut_match_set_name_text  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
        return text  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #81 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                _coconut_case_match_check_0 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            raise ValueError(f"formatShow: bad value {x!r}")  #82 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #78 (line in Coconut source)
                _coconut.match_already_handled()  #78 (line in Coconut source)
            else:  #78 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #78 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatShow)  #73 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def formatParseM(fmt: Format[T.Any], s: str) -> T.Any:  #85 (line in Coconut source)
    """
    formatParseM :: MonadFail m => Format t -> String -> m t
    -- pure(value) if s parses in exactly one way, and otherwise
    --  fail(message)
    """  #90 (line in Coconut source)
    _coconut_case_match_to_1 = [x for x, rest in readP_to_S(fmt.formatReadP, s) if not rest]  #91 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #92 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
        x = _coconut_sentinel  #92 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #92 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_1[0]  #92 (line in Coconut source)
        _coconut_case_match_check_1 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_1:  #92 (line in Coconut source)
        x = _coconut_match_set_name_x  #92 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #92 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #92 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #93 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #94 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #94 (line in Coconut source)
            _coconut_case_match_check_1 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #94 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #94 (line in Coconut source)
            return _coconut_tail_call_of(fail)(f"no parse of {s!r}")  #95 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
        return _coconut_tail_call_of(fail)(f"multiple parses of {s!r}")  #97 (line in Coconut source)


# Building formats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatParseM)  #85 (line in Coconut source)


def _map(to: _coconut.typing.Callable[[T.Any], Maybe], from_: _coconut.typing.Callable[[T.Any], T.Any], fmt: Format) -> Format:  #103 (line in Coconut source)
    """The format for the values that to makes from fmt's, if it can, and that from_ turns back into them."""  #104 (line in Coconut source)
    return Format(  #105 (line in Coconut source)
        lambda x: fmt.formatShowM(from_(x)),  #106 (line in Coconut source)
        (bind)(fmt.formatReadP, (lambda a: maybe(pfail, ReadP.__pure__, to(a)))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #103 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _show_parts(parts: _coconut.typing.Sequence[T.Any], xs: _coconut.typing.Sequence[T.Any]) -> Maybe[str]:  #111 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #113 (line in Coconut source)
            return Just("")  #113 (line in Coconut source)
        _coconut_case_item_0 = parts  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #114 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #114 (line in Coconut source)
            text = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_0)[1:]  #116 (line in Coconut source)
            if (isinstance)(text, str):  #116 (line in Coconut source)
                return (fmap)(_coconut_left_section(_coconut.operator.add, text), _show_parts(_coconut_case_rest_0, xs))  #117 (line in Coconut source)
        _coconut_case_item_1 = parts  #118 (line in Coconut source)
        _coconut_case_item_2 = xs  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            fmt = _coconut_sentinel  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #118 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #118 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) >= 1  #118 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(_coconut_case_item_1)[1:]  #118 (line in Coconut source)
            x = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #118 (line in Coconut source)
            others = _coconut.list(_coconut_case_item_2)[1:]  #118 (line in Coconut source)
            return (bind)(fmt.formatShowM(x),  #118 (line in Coconut source)
                (lambda s: (fmap)(_coconut_left_section(_coconut.operator.add, s), _show_parts(_coconut_case_rest_1, others))))  #119 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 parts, xs', {"parts": '_coconut.typing.Sequence[T.Any]', "xs": '_coconut.typing.Sequence[T.Any]', "return": 'Maybe[str]'})  #112 (line in Coconut source)
    def _show_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #113 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0):  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

                return _coconut_tail_call_of(Just)("")  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) >= 1):  #114 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_4  #114 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.list(_coconut_match_temp_3)[1:]  #114 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_5  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                text = _coconut_match_set_name_text  #114 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #114 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #114 (line in Coconut source)
                if (isinstance)(text, str):  #116 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #114 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                    return (fmap)(_coconut_left_section(_coconut.operator.add, text), _show_parts(rest, xs))  #117 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #118 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) >= 1) and ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #118 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_6[0]  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #118 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_6)[1:]  #118 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_7)[1:]  #118 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_8  #118 (line in Coconut source)
                    _coconut_match_set_name_others = _coconut_match_temp_9  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #118 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                others = _coconut_match_set_name_others  #118 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #118 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                return _coconut_tail_call_of((bind))(fmt.formatShowM(x),  #118 (line in Coconut source)
                    (lambda s: (fmap)(_coconut_left_section(_coconut.operator.add, s), _show_parts(rest, others))))  #119 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_parts:', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _read_parts(parts: _coconut.typing.Sequence[T.Any]) -> ReadP:  #123 (line in Coconut source)

        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 0:  #125 (line in Coconut source)
            return ReadP.__pure__(())  #125 (line in Coconut source)
        _coconut_case_item_3 = parts  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #126 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #126 (line in Coconut source)
            text = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_3)[1:]  #126 (line in Coconut source)
            if (isinstance)(text, str):  #126 (line in Coconut source)
                return (bind)(string(text),  #126 (line in Coconut source)
                    (lambda _: _read_parts(_coconut_case_rest_2)))  #127 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) >= 1:  #129 (line in Coconut source)
            fmt = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(parts)[1:]  #129 (line in Coconut source)
            return (bind)(fmt.formatReadP,  #129 (line in Coconut source)
                (lambda x: (fmap)(lambda xs: (x, *xs), _read_parts(_coconut_case_rest_3))))  #130 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '_coconut.typing.Sequence[T.Any]', "return": 'ReadP'})  #124 (line in Coconut source)
    def _read_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_1:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #125 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 0):  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #125 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                return _coconut_tail_call_of(ReadP.__pure__)(())  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #126 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) >= 1):  #126 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_11[0]  #126 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_11)[1:]  #126 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_12  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                text = _coconut_match_set_name_text  #126 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #126 (line in Coconut source)
                if (isinstance)(text, str):  #126 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #126 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(string(text),  #126 (line in Coconut source)
                        (lambda _: _read_parts(rest)))  #127 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_1 = False  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #129 (line in Coconut source)
                    _coconut_match_set_name_fmt = _coconut_match_temp_13[0]  #129 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #129 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                fmt = _coconut_match_set_name_fmt  #129 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                return _coconut_tail_call_of((bind))(fmt.formatReadP,  #129 (line in Coconut source)
                    (lambda x: (fmap)(lambda xs: (x, *xs), _read_parts(rest))))  #130 (line in Coconut source)



        if _coconut_match_check_1 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_parts:', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




def _sequence(*parts: _coconut.typing.Union[str, Format]) -> Format:  #134 (line in Coconut source)
    """The format for a tuple of what each part that isn't a literal string formats."""  #135 (line in Coconut source)
    return Format(lambda xs: _show_parts(list(parts), list(xs)), _read_parts(list(parts)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #134 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _around(before: str, fmt: Format, after: str) -> Format:  #139 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda xs: Just(xs[0]), lambda x: (x,), _sequence(before, fmt, after))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #139 (line in Coconut source)


def _omitting(default: T.Any, fmt: Format) -> Format:  #143 (line in Coconut source)
    """fmt, except that default is shown as nothing at all."""  #144 (line in Coconut source)
    return Format(  #145 (line in Coconut source)
        lambda x: Just("") if x == default else fmt.formatShowM(x),  #146 (line in Coconut source)
        option(default, fmt.formatReadP))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_omitting)  #143 (line in Coconut source)


_digit: ReadP[str] = satisfy(lambda c: c in "0123456789")  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _read_digits(digits: _coconut.typing.Optional[int]) -> ReadP[str]:  #154 (line in Coconut source)
    """Exactly that many digits, or at least one if it's None."""  #155 (line in Coconut source)
    if digits is not None:  #158 (line in Coconut source)
        return (fmap)("".join, count(digits, _digit))  #157 (line in Coconut source)
    return _coconut_tail_call_of(munch1)(lambda c: c in "0123456789")  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_digits)  #154 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _read_sign(signs: str) -> ReadP[int]:  #163 (line in Coconut source)
    """A sign out of signs, as 1 or -1; only a + has to be there when it's positive."""  #164 (line in Coconut source)
    _coconut_where_sign_0 = (fmap)(lambda c: -1 if c == "-" else 1, satisfy(lambda c: c in signs))  #166 (line in Coconut source)


    if "+" in signs:  #165 (line in Coconut source)
        return _coconut_where_sign_0  #165 (line in Coconut source)
    return _coconut_tail_call_of(option)(1, _coconut_where_sign_0)  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sign)  #163 (line in Coconut source)


def _number(signs: str, digits: _coconut.typing.Optional[int], fraction: bool=False) -> Format:  #169 (line in Coconut source)
    """
    A number whose whole part has a number of digits (or any number, if it's None), after a sign if it's negative
    and signs is "-", or always if signs is "+-"; with fraction, it can have decimals.
    """  #173 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _coconut_where_show_0(x: T.Any) -> Maybe[str]:  #175 (line in Coconut source)
        whole, pico = divmod(_to_pico(abs(x)), _PICO)  #176 (line in Coconut source)
        decimals = f".{pico:012d}".rstrip("0") if pico else ""  #177 (line in Coconut source)
        sign = "-" if x < 0 else "+" if "+" in signs else ""  #178 (line in Coconut source)
        if x < 0 and "-" not in signs:  #181 (line in Coconut source)
            return nothing  #180 (line in Coconut source)
        return _coconut_tail_call_of(Just)(sign + str(whole).zfill(digits or 1) + decimals)  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_show_0, None, lambda: {"T": lambda: T, "Maybe": lambda: Maybe, "str": lambda: str})  #175 (line in Coconut source)


    _coconut_where_decimals__0 = option(  #185 (line in Coconut source)
        "", (bind)(satisfy(lambda c: c in ".,"), (lambda _: munch1(lambda c: c in "0123456789")))  #186 (line in Coconut source)
        ) if fraction else ReadP.__pure__("")  #187 (line in Coconut source)
    _coconut_where_unsigned_0 = (bind)(_read_digits(digits),  #188 (line in Coconut source)
        (lambda whole: (fmap)(_coconut_partial(_to_number, whole), _coconut_where_decimals__0)))  #189 (line in Coconut source)
    _coconut_where_read_0 = (bind)(_read_sign(signs), (lambda sign: (fmap)(lambda n: sign * n, _coconut_where_unsigned_0)))  #191 (line in Coconut source)


    return Format(_coconut_where_show_0, _coconut_where_read_0)  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #169 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _to_number(whole: str, decimals: str) -> _coconut.typing.Union[int, _Fraction]:  #194 (line in Coconut source)
    if decimals:  #195 (line in Coconut source)
        return _coconut_tail_call_of(_whole)(_Fraction(f"{whole}.{decimals}"))  #195 (line in Coconut source)
    return int(whole)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_number)  #194 (line in Coconut source)


def _whole(x: _Fraction) -> _coconut.typing.Union[int, _Fraction]:  #198 (line in Coconut source)
    return int(x) if x.denominator == 1 else x  #198 (line in Coconut source)


# Extended and basic formats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #198 (line in Coconut source)


class _coconut_union_FormatExtension(_coconut.union_base):  #204 (line in Coconut source)
    """
    data FormatExtension = ExtendedFormat | BasicFormat
    -- whether to separate fields, as in 2024-01-05 rather than 20240105
    """  #208 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ExtendedFormat], _coconut.typing.Type[BasicFormat]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormatExtension]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('ExtendedFormat', 'BasicFormat')  #204 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FormatExtension'))(_coconut_union_FormatExtension)  #204 (line in Coconut source)
class ExtendedFormat(_coconut_union_FormatExtension, _coconut.collections.namedtuple("ExtendedFormat", ()), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ()  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)

class BasicFormat(_coconut_union_FormatExtension, _coconut.collections.namedtuple("BasicFormat", ()), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)



if TYPE_CHECKING:  #204 (line in Coconut source)
    FormatExtension = ExtendedFormat | BasicFormat  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_FormatExtension.__union_variants__ = (ExtendedFormat, BasicFormat)  #204 (line in Coconut source)
    _coconut_union_FormatExtension.__union__ = _coconut_union_FormatExtension  #204 (line in Coconut source)
    FormatExtension = _coconut_union_FormatExtension  #204 (line in Coconut source)

if TYPE_CHECKING:  #213 (line in Coconut source)
    def _if_extended(ext: FormatExtension, separator: str) -> str:  #213 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #213 (line in Coconut source)
            if _coconut.isinstance(ext, ExtendedFormat) or _coconut.isinstance(ext, BasicFormat):  #213 (line in Coconut source)
                pass  #213 (line in Coconut source)
            else:  #213 (line in Coconut source)
                _coconut.match_must_be_total(ext)  #213 (line in Coconut source)
        if _coconut.isinstance(ext, ExtendedFormat):  #215 (line in Coconut source)
            return separator  #215 (line in Coconut source)
        if _coconut.isinstance(ext, BasicFormat):  #216 (line in Coconut source)
            return ""  #216 (line in Coconut source)


        raise _coconut.NotImplementedError  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    @_coconut_match_params('1 ext, separator', {"ext": 'FormatExtension', "separator": 'str', "return": 'str'})  #213 (line in Coconut source)
    def _if_extended(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_2:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("separator" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("separator")  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, ExtendedFormat):  #215 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is ExtendedFormat and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, ExtendedFormat, 'ExtendedFormat', 0)  #215 (line in Coconut source)
                    _coconut_match_set_name_separator = _coconut_match_temp_16  #215 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #215 (line in Coconut source)

                return separator  #215 (line in Coconut source)

        if not _coconut_match_check_2:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 2:  #216 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, BasicFormat):  #216 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is BasicFormat and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, BasicFormat, 'BasicFormat', 0)  #216 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_2 = True  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)

                return ""  #216 (line in Coconut source)



        if _coconut_match_check_2 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_extended:', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




@_coconut_tco  #219 (line in Coconut source)
def formatReadPExtension(fmt: _coconut.typing.Callable[[FormatExtension], Format[T.Any]]) -> ReadP:  #219 (line in Coconut source)
    """
    formatReadPExtension :: (FormatExtension -> Format t) -> ReadP t
    -- parses either the extended or the basic format
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(  #224 (line in Coconut source)
        lambda s, i: fmt(ExtendedFormat()).formatReadP.run(s, i) + fmt(  #225 (line in Coconut source)
            BasicFormat()  #226 (line in Coconut source)
        ).formatReadP.run(s, i))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatReadPExtension)  #219 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def parseFormatExtension(fmt: _coconut.typing.Callable[[FormatExtension], Format[T.Any]], s: str) -> T.Any:  #231 (line in Coconut source)
    """
    parseFormatExtension :: MonadFail m => (FormatExtension -> Format t) -> String -> m t
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(formatParseM)(Format(lambda _: nothing, formatReadPExtension(fmt)), s)  #235 (line in Coconut source)


# Dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFormatExtension)  #231 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def _calendar(year: Format, ext: FormatExtension) -> Format:  #241 (line in Coconut source)
    _coconut_where_dash_0 = _if_extended(ext, "-")  #245 (line in Coconut source)


    return _coconut_tail_call_of(_map)(  #242 (line in Coconut source)
        lambda ymd: fromGregorianValid(*ymd), toGregorian, _sequence(year, _coconut_where_dash_0, _number("", 2), _coconut_where_dash_0, _number("", 2)))  #243 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calendar)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _ordinal(year: Format, ext: FormatExtension) -> Format:  #248 (line in Coconut source)
    return _coconut_tail_call_of(_map)(  #249 (line in Coconut source)
        lambda yd: fromOrdinalDateValid(*yd),  #250 (line in Coconut source)
        toOrdinalDate,  #251 (line in Coconut source)
        _sequence(year, _if_extended(ext, "-"), _number("", 3)))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordinal)  #248 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _week_date(year: Format, ext: FormatExtension) -> Format:  #256 (line in Coconut source)
    _coconut_where_dash_1 = _if_extended(ext, "-")  #260 (line in Coconut source)


#: yearFormat :: Format Integer
#: -- yyyy
    return _coconut_tail_call_of(_map)(  #257 (line in Coconut source)
        lambda ywd: fromWeekDateValid(*ywd), toWeekDate, _sequence(year, _coconut_where_dash_1 + "W", _number("", 2), _coconut_where_dash_1, _number("", 1)))  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_week_date)  #256 (line in Coconut source)


yearFormat: Format[int] = _number("-", 4)  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)

#: centuryFormat :: Format Integer
#: -- yy
centuryFormat: Format[int] = _number("-", 2)  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)

#: yearMonthFormat :: Format (Integer, Int)
#: -- yyyy-mm
yearMonthFormat: Format[(_coconut.typing.Tuple[int, int])] = _sequence(yearFormat, "-", _number("", 2))  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def calendarFormat(ext: FormatExtension) -> Format[Day]:  #276 (line in Coconut source)
    """
    calendarFormat :: FormatExtension -> Format Day
    -- yyyy-mm-dd, or yyyymmdd
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_calendar)(yearFormat, ext)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(calendarFormat)  #276 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def ordinalDateFormat(ext: FormatExtension) -> Format[Day]:  #284 (line in Coconut source)
    """
    ordinalDateFormat :: FormatExtension -> Format Day
    -- yyyy-ddd, or yyyyddd
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(_ordinal)(yearFormat, ext)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordinalDateFormat)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def weekDateFormat(ext: FormatExtension) -> Format[Day]:  #292 (line in Coconut source)
    """
    weekDateFormat :: FormatExtension -> Format Day
    -- yyyy-Www-d, or yyyyWwwd
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_week_date)(yearFormat, ext)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekDateFormat)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def weekFormat(ext: FormatExtension) -> Format[(_coconut.typing.Tuple[int, int])]:  #300 (line in Coconut source)
    """
    weekFormat :: FormatExtension -> Format (Year, WeekOfYear)
    -- yyyy-Www, or yyyyWww
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(yearFormat, _if_extended(ext, "-") + "W", _number("", 2))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekFormat)  #300 (line in Coconut source)


yearWeekFormat = weekFormat  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def expandedYearFormat(digits: int) -> Format[int]:  #311 (line in Coconut source)
    """
    expandedYearFormat :: Int -> Format Integer
    -- a year with a sign and any number of digits, such as +02024
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(_number)("+-", digits)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedYearFormat)  #311 (line in Coconut source)


expandedCenturyFormat = expandedYearFormat  #319 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def expandedYearMonthFormat(digits: int) -> Format[(_coconut.typing.Tuple[int, int])]:  #322 (line in Coconut source)
    """
    expandedYearMonthFormat :: Int -> Format (Integer, Int)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(expandedYearFormat(digits), "-", _number("", 2))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedYearMonthFormat)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def expandedCalendarFormat(digits: int, ext: FormatExtension) -> Format[Day]:  #329 (line in Coconut source)
    """
    expandedCalendarFormat :: Int -> FormatExtension -> Format Day
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_calendar)(expandedYearFormat(digits), ext)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedCalendarFormat)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def expandedOrdinalDateFormat(digits: int, ext: FormatExtension) -> Format[Day]:  #336 (line in Coconut source)
    """
    expandedOrdinalDateFormat :: Int -> FormatExtension -> Format Day
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(_ordinal)(expandedYearFormat(digits), ext)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedOrdinalDateFormat)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def expandedWeekFormat(digits: int, ext: FormatExtension) -> Format[(_coconut.typing.Tuple[int, int])]:  #343 (line in Coconut source)
    """
    expandedWeekFormat :: Int -> FormatExtension -> Format (Year, WeekOfYear)
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(expandedYearFormat(digits), _if_extended(ext, "-") + "W", _number("", 2))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedWeekFormat)  #343 (line in Coconut source)


expandedYearWeekFormat = expandedWeekFormat  #350 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def expandedWeekDateFormat(digits: int, ext: FormatExtension) -> Format[Day]:  #353 (line in Coconut source)
    """
    expandedWeekDateFormat :: Int -> FormatExtension -> Format Day
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(_week_date)(expandedYearFormat(digits), ext)  #357 (line in Coconut source)


# Times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedWeekDateFormat)  #353 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def isoMakeTimeOfDayValid(hour: int, minute: int, sec: T.Any) -> Maybe[TimeOfDay]:  #363 (line in Coconut source)
    """
    isoMakeTimeOfDayValid :: Int -> Int -> Pico -> Maybe TimeOfDay
    -- like makeTimeOfDayValid, but allows 24:00:00
    """  #367 (line in Coconut source)
    if (hour, minute, sec) == (24, 0, 0):  #370 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TimeOfDay(24, 0, 0))  #369 (line in Coconut source)
    return _coconut_tail_call_of(makeTimeOfDayValid)(hour, minute, sec)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isoMakeTimeOfDayValid)  #363 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def _time_from_minutes(hour: int, minutes: T.Any) -> Maybe[TimeOfDay]:  #375 (line in Coconut source)
    return _coconut_tail_call_of(isoMakeTimeOfDayValid)(  #376 (line in Coconut source)
        hour, _math.floor(minutes), _whole(_Fraction(minutes) % 1 * 60))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time_from_minutes)  #375 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def timeOfDayFormat(ext: FormatExtension) -> Format[TimeOfDay]:  #381 (line in Coconut source)
    """
    timeOfDayFormat :: FormatExtension -> Format TimeOfDay
    -- hh:mm:ss[.ss], or hhmmss[.ss]
    """  #385 (line in Coconut source)
    _coconut_where_colon_0 = _if_extended(ext, ":")  #391 (line in Coconut source)


    return _coconut_tail_call_of(_map)(  #386 (line in Coconut source)
        lambda hms: isoMakeTimeOfDayValid(*hms),  #387 (line in Coconut source)
        lambda tod: (tod.todHour, tod.todMin, tod.todSec),  #388 (line in Coconut source)
        _sequence(_number("", 2), _coconut_where_colon_0, _number("", 2), _coconut_where_colon_0, _number("", 2, True)))  #389 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayFormat)  #381 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def hourMinuteFormat(ext: FormatExtension) -> Format[TimeOfDay]:  #394 (line in Coconut source)
    """
    hourMinuteFormat :: FormatExtension -> Format TimeOfDay
    -- hh:mm[.mm], or hhmm[.mm]
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(_map)(  #399 (line in Coconut source)
        lambda hm: _time_from_minutes(*hm),  #400 (line in Coconut source)
        lambda tod: (tod.todHour, tod.todMin + _Fraction(tod.todSec) / 60),  #401 (line in Coconut source)
        _sequence(_number("", 2), _if_extended(ext, ":"), _number("", 2, True)))  #402 (line in Coconut source)


#: hourFormat :: Format TimeOfDay
#: -- hh[.hh]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hourMinuteFormat)  #394 (line in Coconut source)


hourFormat: Format[TimeOfDay] = _map(  #408 (line in Coconut source)
    lambda hours: _time_from_minutes(_math.floor(hours), _Fraction(hours) % 1 * 60),  #409 (line in Coconut source)
    lambda tod: tod.todHour + (tod.todMin + _Fraction(tod.todSec) / 60) / 60,  #410 (line in Coconut source)
    _number("", 2, True))  #411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #408 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #415 (line in Coconut source)
def withTimeDesignator(fmt: Format[_coconut_typevar_A_2]) -> Format[_coconut_typevar_A_2]:  #415 (line in Coconut source)
    """
    withTimeDesignator :: Format t -> Format t
    -- Tx
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(_around)("T", fmt, "")  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTimeDesignator)  #415 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #423 (line in Coconut source)

@_coconut_tco  #423 (line in Coconut source)
def withUTCDesignator(fmt: Format[_coconut_typevar_A_3]) -> Format[_coconut_typevar_A_3]:  #423 (line in Coconut source)
    """
    withUTCDesignator :: Format t -> Format t
    -- xZ
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(_around)("", fmt, "Z")  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withUTCDesignator)  #423 (line in Coconut source)


_sign: Format[int] = Format(lambda x: Just("-" if x < 0 else "+"), _read_sign("+-"))  #431 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #431 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def timeOffsetFormat(ext: FormatExtension) -> Format[TimeZone]:  #434 (line in Coconut source)
    """
    timeOffsetFormat :: FormatExtension -> Format TimeZone
    -- +hh:mm, or +hhmm
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of(_map)(  #439 (line in Coconut source)
        lambda parts: Just(minutesToTimeZone(parts[0] * (parts[1] * 60 + parts[2]))),  #440 (line in Coconut source)
        lambda tz: (tz.timeZoneMinutes, *divmod(abs(tz.timeZoneMinutes), 60)),  #441 (line in Coconut source)
        _sequence(_sign, _number("", 2), _if_extended(ext, ":"), _number("", 2)))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOffsetFormat)  #434 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #446 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def timeAndOffsetFormat(fmt: Format[_coconut_typevar_A_4], ext: FormatExtension) -> Format[(_coconut.typing.Tuple[_coconut_typevar_A_4, TimeZone])]:  #446 (line in Coconut source)
    """
    timeAndOffsetFormat :: Format t -> FormatExtension -> Format (t, TimeZone)
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(fmt, timeOffsetFormat(ext))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeAndOffsetFormat)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def timeOfDayAndOffsetFormat(ext: FormatExtension) -> Format[(_coconut.typing.Tuple[TimeOfDay, TimeZone])]:  #453 (line in Coconut source)
    """
    timeOfDayAndOffsetFormat :: FormatExtension -> Format (TimeOfDay, TimeZone)
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(timeAndOffsetFormat)(timeOfDayFormat(ext), ext)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayAndOffsetFormat)  #453 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #460 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def dayAndTimeFormat(day: Format[_coconut_typevar_A_5], time: Format[_coconut_typevar_B_0]) -> Format[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_0])]:  #460 (line in Coconut source)
    """
    dayAndTimeFormat :: Format day -> Format time -> Format (day, time)
    -- xTy
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(day, "T", time)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayAndTimeFormat)  #460 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def localTimeFormat(day: Format[Day], time: Format[TimeOfDay]) -> Format[LocalTime]:  #468 (line in Coconut source)
    """
    localTimeFormat :: Format Day -> Format TimeOfDay -> Format LocalTime
    -- xTy
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_map)(  #473 (line in Coconut source)
        lambda dt: Just(LocalTime(*dt)),  #474 (line in Coconut source)
        lambda t: (t.localDay, t.localTimeOfDay),  #475 (line in Coconut source)
        _sequence(day, "T", time))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeFormat)  #468 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def zonedTimeFormat(  #480 (line in Coconut source)
    day: Format[Day],  #481 (line in Coconut source)
    time: Format[TimeOfDay],  #482 (line in Coconut source)
    ext: FormatExtension  #483 (line in Coconut source)
    ) -> Format[ZonedTime]:  #484 (line in Coconut source)
    """
    zonedTimeFormat :: Format Day -> Format TimeOfDay -> FormatExtension -> Format ZonedTime
    -- xTy+hh:mm, or xTy+hhmm
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(_map)(  #489 (line in Coconut source)
        lambda tz: Just(ZonedTime(*tz)),  #490 (line in Coconut source)
        lambda t: (t.zonedTimeToLocalTime, t.zonedTimeZone),  #491 (line in Coconut source)
        timeAndOffsetFormat(localTimeFormat(day, time), ext))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTimeFormat)  #480 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def utcTimeFormat(day: Format[Day], time: Format[TimeOfDay]) -> Format[UTCTime]:  #496 (line in Coconut source)
    """
    utcTimeFormat :: Format Day -> Format TimeOfDay -> Format UTCTime
    -- xTyZ
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(_map)(  #501 (line in Coconut source)
        lambda t: Just(localTimeToUTC(utc, t)),  #502 (line in Coconut source)
        _coconut_partial(utcToLocalTime, utc),  #503 (line in Coconut source)
        withUTCDesignator(localTimeFormat(day, time)))  #504 (line in Coconut source)


# Lengths of time and intervals:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcTimeFormat)  #496 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _designated(number: Format, letter: str) -> Format:  #511 (line in Coconut source)
    """A number and the letter that says what it counts, left out if it's 0."""  #512 (line in Coconut source)
    return _coconut_tail_call_of(_omitting)(0, _around("", number, letter))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_designated)  #511 (line in Coconut source)


_integer: Format[int] = _number("-", None)  #516 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #516 (line in Coconut source)
_days_parts: T.List[Format] = [_designated(_integer, letter) for letter in "YMWD"]  #517 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #517 (line in Coconut source)
_time_part: Format = _omitting(  #518 (line in Coconut source)
    (0, 0, 0),  #519 (line in Coconut source)
    _sequence(  #520 (line in Coconut source)
        "T",  #521 (line in Coconut source)
        _designated(_integer, "H"),  #522 (line in Coconut source)
        _designated(_integer, "M"),  #523 (line in Coconut source)
        _designated(_number("-", None, True), "S")))  #524 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #518 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def _duration(to: _coconut.typing.Callable[[T.Any], T.Any], from_: _coconut.typing.Callable[[T.Any], T.Any], fmt: Format) -> Format:  #529 (line in Coconut source)
    """P and then fmt, or 0D if fmt has nothing to show."""  #530 (line in Coconut source)
    return _coconut_tail_call_of(_around)(  #531 (line in Coconut source)
        "P",  #532 (line in Coconut source)
        Format(  #533 (line in Coconut source)
            lambda x: (fmap)(_coconut_complex_partial(_coconut_bool_or, {1: "0D"}, 2, ()), fmt.formatShowM(from_(x))),  #534 (line in Coconut source)
            (fmap)(to, fmt.formatReadP)),  #535 (line in Coconut source)
        "")  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_duration)  #529 (line in Coconut source)


def _split_time(t: NominalDiffTime) -> (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[int, int, _Fraction])]):  #541 (line in Coconut source)
    """The days, hours, minutes, and seconds in t."""  #542 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_in_day_0 = quotRem(t.picoseconds, 86400 * _PICO)  #544 (line in Coconut source)
    _coconut_where_hours_0, _coconut_where_in_hour_0 = quotRem(_coconut_where_in_day_0, 3600 * _PICO)  #545 (line in Coconut source)
    _coconut_where_minutes_0, _coconut_where_pico_0 = quotRem(_coconut_where_in_hour_0, 60 * _PICO)  #546 (line in Coconut source)


    return (_coconut_where_days_0, (_coconut_where_hours_0, _coconut_where_minutes_0, _Fraction(_coconut_where_pico_0, _PICO)))  #543 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_time)  #541 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def _join_time(days: int, hours: int, minutes: int, seconds: T.Any) -> NominalDiffTime:  #549 (line in Coconut source)
    return _coconut_tail_call_of(NominalDiffTime)(  #550 (line in Coconut source)
        ((days * 24 + hours) * 60 + minutes) * 60 * _PICO + _to_pico(seconds))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join_time)  #549 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #555 (line in Coconut source)

def _days_and_time(months: int, days: int, hms: _coconut_typevar_A_6) -> (_coconut.typing.Tuple[CalendarDiffDays, _coconut_typevar_A_6]):  #555 (line in Coconut source)
    return (CalendarDiffDays(months, days), hms)  #555 (line in Coconut source)


#: durationDaysFormat :: Format CalendarDiffDays
#: -- PyYmMdD (leaving out what's 0), and also parses wW for weeks
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_days_and_time)  #555 (line in Coconut source)


durationDaysFormat: Format[CalendarDiffDays] = _duration(  #560 (line in Coconut source)
    lambda ymwd: CalendarDiffDays(ymwd[0] * 12 + ymwd[1], ymwd[2] * 7 + ymwd[3]),  #561 (line in Coconut source)
    lambda d: (*quotRem(d.cdMonths, 12), 0, d.cdDays),  #562 (line in Coconut source)
    _sequence(*_days_parts))  #563 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #560 (line in Coconut source)

#: durationTimeFormat :: Format CalendarDiffTime
#: -- PyYmMdDThHmMs[.ss]S (leaving out what's 0)
durationTimeFormat: Format[CalendarDiffTime] = _duration(  #568 (line in Coconut source)
    lambda parts: CalendarDiffTime(  #569 (line in Coconut source)
        parts[0] * 12 + parts[1], _join_time(parts[2] * 7 + parts[3], *parts[4])),  #570 (line in Coconut source)
    lambda d: (*quotRem(d.ctMonths, 12), 0, *_split_time(d.ctTime)),  #572 (line in Coconut source)
    _sequence(*(_days_parts + [_time_part,])))  #573 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #568 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def alternativeDurationDaysFormat(ext: FormatExtension) -> Format[CalendarDiffDays]:  #577 (line in Coconut source)
    """
    alternativeDurationDaysFormat :: FormatExtension -> Format CalendarDiffDays
    -- Pyyyy-mm-dd, or Pyyyymmdd
    """  #581 (line in Coconut source)
    _coconut_where_dash_2 = _if_extended(ext, "-")  #587 (line in Coconut source)


    return _coconut_tail_call_of(_map)(  #582 (line in Coconut source)
        lambda ymd: Just(CalendarDiffDays(ymd[0] * 12 + ymd[1], ymd[2])),  #583 (line in Coconut source)
        lambda d: (*quotRem(d.cdMonths, 12), d.cdDays),  #584 (line in Coconut source)
        _sequence("P", _number("", 4), _coconut_where_dash_2, _number("", 2), _coconut_where_dash_2, _number("", 2)))  #585 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternativeDurationDaysFormat)  #577 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def alternativeDurationTimeFormat(ext: FormatExtension) -> Format[CalendarDiffTime]:  #590 (line in Coconut source)
    """
    alternativeDurationTimeFormat :: FormatExtension -> Format CalendarDiffTime
    -- Pyyyy-mm-ddThh:mm:ss[.ss], or PyyyymmddThhmmss[.ss]
    """  #594 (line in Coconut source)
    _coconut_where_colon_1 = _if_extended(ext, ":")  #600 (line in Coconut source)
    _coconut_where_hms_format_0 = _sequence(  #601 (line in Coconut source)
        _number("", 2), _coconut_where_colon_1, _number("", 2), _coconut_where_colon_1, _number("", 2, True))  #602 (line in Coconut source)


    return _coconut_tail_call_of(_map)(  #595 (line in Coconut source)
        lambda parts: Just(CalendarDiffTime(parts[0].cdMonths, _join_time(parts[0].cdDays, *parts[1]))),  #596 (line in Coconut source)
        lambda d: _days_and_time(d.ctMonths, *_split_time(d.ctTime)),  #597 (line in Coconut source)
        _sequence(alternativeDurationDaysFormat(ext), "T", _coconut_where_hms_format_0))  #598 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternativeDurationTimeFormat)  #590 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #606 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #606 (line in Coconut source)

@_coconut_tco  #606 (line in Coconut source)
def intervalFormat(start: Format[_coconut_typevar_A_7], end: Format[_coconut_typevar_B_1]) -> Format[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_1])]:  #606 (line in Coconut source)
    """
    intervalFormat :: Format a -> Format b -> Format (a, b)
    -- x/y
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(start, "/", end)  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intervalFormat)  #606 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #614 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #614 (line in Coconut source)

@_coconut_tco  #614 (line in Coconut source)
def recurringIntervalFormat(start: Format[_coconut_typevar_A_8], end: Format[_coconut_typevar_B_2]) -> Format[(_coconut.typing.Tuple[int, _coconut_typevar_A_8, _coconut_typevar_B_2])]:  #614 (line in Coconut source)
    """
    recurringIntervalFormat :: Format a -> Format b -> Format (Int, a, b)
    -- Rn/x/y
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)("R", _integer, "/", start, "/", end)  #619 (line in Coconut source)


# Each type's usual format:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(recurringIntervalFormat)  #614 (line in Coconut source)


_extended = ExtendedFormat()  #624 (line in Coconut source)
_iso_formats: T.Dict[T.Any, Format[T.Any]] = {  #625 (line in Coconut source)
    Day: calendarFormat(_extended),  #626 (line in Coconut source)
    TimeOfDay: timeOfDayFormat(_extended),  #627 (line in Coconut source)
    LocalTime: localTimeFormat(calendarFormat(_extended), timeOfDayFormat(_extended)),  #628 (line in Coconut source)
    ZonedTime: zonedTimeFormat(  #629 (line in Coconut source)
        calendarFormat(_extended), timeOfDayFormat(_extended), _extended),  #630 (line in Coconut source)
    UTCTime: utcTimeFormat(calendarFormat(_extended), timeOfDayFormat(_extended)),  #632 (line in Coconut source)
    TimeZone: timeOffsetFormat(_extended),  #633 (line in Coconut source)
    CalendarDiffDays: durationDaysFormat,  #634 (line in Coconut source)
    CalendarDiffTime: durationTimeFormat}  #635 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #625 (line in Coconut source)


if TYPE_CHECKING:  #639 (line in Coconut source)
    def iso8601Format(tp: T.Any) -> Format[T.Any]:  #639 (line in Coconut source)
        """
    iso8601Format :: ISO8601 t => Format t
    -- the usual format of the type tp: Day, TimeOfDay, LocalTime, ZonedTime,
    --  UTCTime, TimeZone, CalendarDiffDays, or CalendarDiffTime
    """  #639 (line in Coconut source)

        _coconut_case_tp_0 = tp  #646 (line in Coconut source)
        if unalias(_coconut_case_tp_0) in _iso_formats:  #646 (line in Coconut source)
            return _iso_formats[unalias(_coconut_case_tp_0)]  #646 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #647 (line in Coconut source)
        raise TypeError(f"iso8601Format: no ISO 8601 format for {_coconut_case_tp_1!r}")  #648 (line in Coconut source)


else:  #639 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'Format[T.Any]'})  #639 (line in Coconut source)
    def iso8601Format(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #639 (line in Coconut source)
        """
    iso8601Format :: ISO8601 t => Format t
    -- the usual format of the type tp: Day, TimeOfDay, LocalTime, ZonedTime,
    --  UTCTime, TimeZone, CalendarDiffDays, or CalendarDiffTime
    """  #639 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #639 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #639 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #639 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #639 (line in Coconut source)
        if not _coconut_match_check_3:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #646 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_20  #646 (line in Coconut source)
                if not _coconut_match_kwargs:  #646 (line in Coconut source)
                    _coconut_match_check_3 = True  #646 (line in Coconut source)
            if _coconut_match_check_3:  #646 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #646 (line in Coconut source)
                if unalias(tp) in _iso_formats:  #646 (line in Coconut source)

                    return _iso_formats[unalias(tp)]  #646 (line in Coconut source)
                else:  #646 (line in Coconut source)
                    _coconut_match_check_3 = False  #646 (line in Coconut source)

        if not _coconut_match_check_3:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #647 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #647 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_21  #647 (line in Coconut source)
                if not _coconut_match_kwargs:  #647 (line in Coconut source)
                    _coconut_match_check_3 = True  #647 (line in Coconut source)
            if _coconut_match_check_3:  #647 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #647 (line in Coconut source)

                raise TypeError(f"iso8601Format: no ISO 8601 format for {tp!r}")  #648 (line in Coconut source)



        if _coconut_match_check_3 is False:  #639 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def iso8601Format:', _coconut_match_args, _coconut_match_kwargs)  #639 (line in Coconut source)




@_coconut_tco  #651 (line in Coconut source)
def iso8601Show(t: T.Any) -> str:  #651 (line in Coconut source)
    """
    iso8601Show :: ISO8601 t => t -> String
    -- e.g. 2024-01-05, 12:30:00.5, 2024-01-05T12:30:00Z, 2024-01-05T12:30:00+01:00, P1M2D
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(formatShow)(iso8601Format(type(t)), t)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601Show)  #651 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def iso8601ParseM(tp: T.Any, s: str) -> T.Any:  #659 (line in Coconut source)
    """
    iso8601ParseM :: (MonadFail m, ISO8601 t) => String -> m t
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(formatParseM)(iso8601Format(tp), s)  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601ParseM)  #659 (line in Coconut source)


__all__ = [  #666 (line in Coconut source)
    "Format",  #667 (line in Coconut source)
    "MkFormat",  #668 (line in Coconut source)
    "formatShowM",  #669 (line in Coconut source)
    "formatShow",  #670 (line in Coconut source)
    "formatReadP",  #671 (line in Coconut source)
    "formatParseM",  #672 (line in Coconut source)
    "iso8601Format",  #673 (line in Coconut source)
    "iso8601Show",  #674 (line in Coconut source)
    "iso8601ParseM",  #675 (line in Coconut source)
    "FormatExtension",  #676 (line in Coconut source)
    "ExtendedFormat",  #677 (line in Coconut source)
    "BasicFormat",  #678 (line in Coconut source)
    "formatReadPExtension",  #679 (line in Coconut source)
    "parseFormatExtension",  #680 (line in Coconut source)
    "calendarFormat",  #681 (line in Coconut source)
    "yearMonthFormat",  #682 (line in Coconut source)
    "yearFormat",  #683 (line in Coconut source)
    "centuryFormat",  #684 (line in Coconut source)
    "expandedCalendarFormat",  #685 (line in Coconut source)
    "expandedYearMonthFormat",  #686 (line in Coconut source)
    "expandedYearFormat",  #687 (line in Coconut source)
    "expandedCenturyFormat",  #688 (line in Coconut source)
    "ordinalDateFormat",  #689 (line in Coconut source)
    "expandedOrdinalDateFormat",  #690 (line in Coconut source)
    "weekDateFormat",  #691 (line in Coconut source)
    "weekFormat",  #692 (line in Coconut source)
    "yearWeekFormat",  #693 (line in Coconut source)
    "expandedWeekDateFormat",  #694 (line in Coconut source)
    "expandedWeekFormat",  #695 (line in Coconut source)
    "expandedYearWeekFormat",  #696 (line in Coconut source)
    "timeOfDayFormat",  #697 (line in Coconut source)
    "hourMinuteFormat",  #698 (line in Coconut source)
    "hourFormat",  #699 (line in Coconut source)
    "withTimeDesignator",  #700 (line in Coconut source)
    "withUTCDesignator",  #701 (line in Coconut source)
    "timeOffsetFormat",  #702 (line in Coconut source)
    "timeOfDayAndOffsetFormat",  #703 (line in Coconut source)
    "localTimeFormat",  #704 (line in Coconut source)
    "zonedTimeFormat",  #705 (line in Coconut source)
    "utcTimeFormat",  #706 (line in Coconut source)
    "dayAndTimeFormat",  #707 (line in Coconut source)
    "timeAndOffsetFormat",  #708 (line in Coconut source)
    "durationDaysFormat",  #709 (line in Coconut source)
    "durationTimeFormat",  #710 (line in Coconut source)
    "alternativeDurationDaysFormat",  #711 (line in Coconut source)
    "alternativeDurationTimeFormat",  #712 (line in Coconut source)
    "intervalFormat",  #713 (line in Coconut source)
    "recurringIntervalFormat",  #714 (line in Coconut source)
    "isoMakeTimeOfDayValid"]  #715 (line in Coconut source)
