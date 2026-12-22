#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97cf8f38

# Compiled with Coconut version 3.4.0-post_dev11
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
    _coconut_match_set_name_text = _coconut_sentinel  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #79 (line in Coconut source)
        text = _coconut_sentinel  #79 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #79 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  #79 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #79 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_0[0]  #79 (line in Coconut source)
            _coconut_case_match_check_0 = True  #79 (line in Coconut source)
    if _coconut_case_match_check_0:  #79 (line in Coconut source)
        if _coconut_match_set_name_text is not _coconut_sentinel:  #79 (line in Coconut source)
            text = _coconut_match_set_name_text  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
        return text  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #81 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  #81 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                _coconut_case_match_check_0 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            raise ValueError("formatShow: bad value {_coconut_format_0!r}".format(_coconut_format_0=(x)))  #82 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just) or _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #78 (line in Coconut source)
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
    _coconut_match_temp_2 = False  #92 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #92 (line in Coconut source)
        x = _coconut_sentinel  #92 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #92 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)  #92 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_1[0]  #92 (line in Coconut source)
        _coconut_case_match_check_1 = True  #92 (line in Coconut source)
    if _coconut_case_match_check_1:  #92 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #92 (line in Coconut source)
            x = _coconut_match_set_name_x  #92 (line in Coconut source)
    if _coconut_case_match_check_1 and (_coconut_match_temp_2):  #92 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #92 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #93 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #94 (line in Coconut source)
        _coconut_match_temp_3 = False  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #94 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #94 (line in Coconut source)
            _coconut_match_temp_3 = _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)  #94 (line in Coconut source)
            _coconut_case_match_check_1 = True  #94 (line in Coconut source)
        if _coconut_case_match_check_1 and (_coconut_match_temp_3):  #94 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #94 (line in Coconut source)
            return _coconut_tail_call_of(fail)("no parse of {_coconut_format_0!r}".format(_coconut_format_0=(s)))  #95 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
        return _coconut_tail_call_of(fail)("multiple parses of {_coconut_format_0!r}".format(_coconut_format_0=(s)))  #97 (line in Coconut source)


# Building formats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatParseM)  #85 (line in Coconut source)


def _map(to: _coconut.typing.Callable[[T.Any], Maybe], from_: _coconut.typing.Callable[[T.Any], T.Any], fmt: Format) -> Format:  #103 (line in Coconut source)
    """The format for the values that to makes from fmt's, if it can, and that from_ turns back into them."""  #104 (line in Coconut source)
    return Format(lambda x: fmt.formatShowM(from_(x)), (bind)(fmt.formatReadP, (lambda a: maybe(pfail, ReadP.__pure__, to(a)))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #103 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _show_parts(parts: _coconut.typing.Sequence[T.Any], xs: _coconut.typing.Sequence[T.Any]) -> Maybe[str]:  #111 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 parts, xs', {"parts": '_coconut.typing.Sequence[T.Any]', "xs": '_coconut.typing.Sequence[T.Any]', "return": 'Maybe[str]'})  #112 (line in Coconut source)
    def _show_parts(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #111 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #111 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #111 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 0):  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                _coconut_match_temp_4 = False  #113 (line in Coconut source)
                if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #113 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_4):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

            if _coconut_match_check_0:  #113 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("")  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) >= 1):  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                _coconut_match_temp_6 = False  #114 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                    text = _coconut_sentinel  #114 (line in Coconut source)
                    rest = _coconut_sentinel  #114 (line in Coconut source)
                    xs = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #114 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #114 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)  #114 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_8  #114 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_7[1:])  #114 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #114 (line in Coconut source)
                        text = _coconut_match_set_name_text  #114 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #114 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #114 (line in Coconut source)
                    if _coconut_match_set_name_xs is not _coconut_sentinel:  #114 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #114 (line in Coconut source)
                if _coconut_match_check_0 and not ((isinstance)(text, str)):  #114 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_6):  #114 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

            if _coconut_match_check_0:  #114 (line in Coconut source)

                    if TYPE_CHECKING:  #114 (line in Coconut source)
                        assert (isinstance)(text, str)  #114 (line in Coconut source)
                    return (fmap)(_coconut_left_section(_coconut.operator.add, text), _show_parts(rest, xs))  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) >= 1) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) >= 1):  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                _coconut_match_temp_10 = False  #115 (line in Coconut source)
                _coconut_match_temp_11 = False  #115 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_others = _coconut_sentinel  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    fmt = _coconut_sentinel  #115 (line in Coconut source)
                    rest = _coconut_sentinel  #115 (line in Coconut source)
                    x = _coconut_sentinel  #115 (line in Coconut source)
                    others = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) >= 1) and ((_coconut.isinstance(_coconut_match_temp_13, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #115 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)  #115 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_temp_12[0]  #115 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #115 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_12[1:])  #115 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.list(_coconut_match_temp_13[1:])  #115 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14  #115 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_15  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    if _coconut_match_set_name_fmt is not _coconut_sentinel:  #115 (line in Coconut source)
                        fmt = _coconut_match_set_name_fmt  #115 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #115 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #115 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #115 (line in Coconut source)
                        x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    if _coconut_match_set_name_others is not _coconut_sentinel:  #115 (line in Coconut source)
                        others = _coconut_match_set_name_others  #115 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_10 or _coconut_match_temp_11):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _show_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

            if _coconut_match_check_0:  #115 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(fmt.formatShowM(x), (lambda s: (fmap)(_coconut_left_section(_coconut.operator.add, s), _show_parts(rest, others))))  #115 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_parts:', _coconut_match_args)  #111 (line in Coconut source)




if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def _read_parts(parts: _coconut.typing.Sequence[T.Any]) -> ReadP:  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '_coconut.typing.Sequence[T.Any]', "return": 'ReadP'})  #119 (line in Coconut source)
    def _read_parts(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #118 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #118 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if not TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #120 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) == 0):  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
                _coconut_match_temp_16 = False  #120 (line in Coconut source)
                if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #120 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 0):  #120 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_16):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

            if _coconut_match_check_1:  #120 (line in Coconut source)

                    return _coconut_tail_call_of(ReadP.__pure__)(())  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) >= 1):  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                _coconut_match_temp_18 = False  #121 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                    text = _coconut_sentinel  #121 (line in Coconut source)
                    rest = _coconut_sentinel  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) >= 1):  #121 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)  #121 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_19[0]  #121 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_19[1:])  #121 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_20  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
                if _coconut_match_check_1:  #121 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #121 (line in Coconut source)
                        text = _coconut_match_set_name_text  #121 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #121 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #121 (line in Coconut source)
                if _coconut_match_check_1 and not ((isinstance)(text, str)):  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #121 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_18):  #121 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

            if _coconut_match_check_1:  #121 (line in Coconut source)

                    if TYPE_CHECKING:  #121 (line in Coconut source)
                        assert (isinstance)(text, str)  #121 (line in Coconut source)
                    return _coconut_tail_call_of((bind))(string(text), (lambda _: _read_parts(rest)))  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and ((_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[0]) >= 1):  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
                _coconut_match_temp_21 = False  #122 (line in Coconut source)
                _coconut_match_set_name_fmt = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #122 (line in Coconut source)
                if TYPE_CHECKING:  #122 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                    fmt = _coconut_sentinel  #122 (line in Coconut source)
                    rest = _coconut_sentinel  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) >= 1):  #122 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)  #122 (line in Coconut source)
                        _coconut_match_set_name_fmt = _coconut_match_temp_22[0]  #122 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.list(_coconut_match_temp_22[1:])  #122 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_23  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                if _coconut_match_check_1:  #122 (line in Coconut source)
                    if _coconut_match_set_name_fmt is not _coconut_sentinel:  #122 (line in Coconut source)
                        fmt = _coconut_match_set_name_fmt  #122 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #122 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #122 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_21):  #122 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

            if _coconut_match_check_1:  #122 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(fmt.formatReadP, (lambda x: (fmap)(lambda xs: (x, *xs), _read_parts(rest))))  #122 (line in Coconut source)



        if _coconut_match_check_1 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_parts:', _coconut_match_args)  #118 (line in Coconut source)




def _sequence(*parts: _coconut.typing.Union[str, Format]) -> Format:  #125 (line in Coconut source)
    """The format for a tuple of what each part that isn't a literal string formats."""  #126 (line in Coconut source)
    return Format(lambda xs: _show_parts(list(parts), list(xs)), _read_parts(list(parts)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #125 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _around(before: str, fmt: Format, after: str) -> Format:  #130 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda xs: Just(xs[0]), lambda x: (x,), _sequence(before, fmt, after))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #130 (line in Coconut source)


def _omitting(default: T.Any, fmt: Format) -> Format:  #134 (line in Coconut source)
    """fmt, except that default is shown as nothing at all."""  #135 (line in Coconut source)
    return Format(lambda x: Just("") if x == default else fmt.formatShowM(x), option(default, fmt.formatReadP))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_omitting)  #134 (line in Coconut source)


_digit: ReadP[str] = satisfy(lambda c: c in "0123456789")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _read_digits(digits: _coconut.typing.Optional[int]) -> ReadP[str]:  #142 (line in Coconut source)
    """Exactly that many digits, or at least one if it's None."""  #143 (line in Coconut source)
    if digits is not None:  #144 (line in Coconut source)
        return (fmap)("".join, count(digits, _digit))  #144 (line in Coconut source)
    return _coconut_tail_call_of(munch1)(lambda c: c in "0123456789")  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_digits)  #142 (line in Coconut source)


def _read_sign(signs: str) -> ReadP[int]:  #147 (line in Coconut source)
    """A sign out of signs, as 1 or -1; only a + has to be there when it's positive."""  #148 (line in Coconut source)
    _coconut_where_sign_0 = (fmap)(lambda c: -1 if c == "-" else 1, satisfy(lambda c: c in signs))  #150 (line in Coconut source)


    return _coconut_where_sign_0 if "+" in signs else option(1, _coconut_where_sign_0)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sign)  #147 (line in Coconut source)


def _number(signs: str, digits: _coconut.typing.Optional[int], fraction: bool=False) -> Format:  #153 (line in Coconut source)
    """
    A number whose whole part has a number of digits (or any number, if it's None), after a sign if it's negative
    and signs is "-", or always if signs is "+-"; with fraction, it can have decimals.
    """  #157 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _coconut_where_show_0(_coconut_where_x_0: T.Any) -> Maybe[str]:  #159 (line in Coconut source)
        _coconut_where_whole_0, _coconut_where_pico_0 = divmod(_to_pico(abs(_coconut_where_x_0)), _PICO)  #160 (line in Coconut source)
        _coconut_where_decimals_0 = ".{_coconut_format_0:012d}".format(_coconut_format_0=(_coconut_where_pico_0)).rstrip("0") if _coconut_where_pico_0 else ""  #161 (line in Coconut source)
        _coconut_where_sign_1 = "-" if _coconut_where_x_0 < 0 else "+" if "+" in signs else ""  #162 (line in Coconut source)
        if _coconut_where_x_0 < 0 and "-" not in signs:  #163 (line in Coconut source)
            return nothing  #163 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_sign_1 + str(_coconut_where_whole_0).zfill(digits or 1) + _coconut_where_decimals_0)  #163 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_show_0, None, {"T": lambda: T, "Maybe": lambda: Maybe, "str": lambda: str})  #159 (line in Coconut source)


    _coconut_where_decimals__0 = option("", (bind)(satisfy(lambda c: c in ".,"), (lambda _: munch1(lambda c: c in "0123456789")))) if fraction else ReadP.__pure__("")  #165 (line in Coconut source)
    _coconut_where_unsigned_0 = (bind)(_read_digits(digits), (lambda _coconut_where_whole_0: (fmap)(_coconut_partial(_to_number, _coconut_where_whole_0), _coconut_where_decimals__0)))  #168 (line in Coconut source)
    _coconut_where_read_0 = (bind)(_read_sign(signs), (lambda _coconut_where_sign_1: (fmap)(lambda n: _coconut_where_sign_1 * n, _coconut_where_unsigned_0)))  #169 (line in Coconut source)


    return Format(_coconut_where_show_0, _coconut_where_read_0)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _to_number(whole: str, decimals: str) -> _coconut.typing.Union[int, _Fraction]:  #172 (line in Coconut source)
    if decimals:  #173 (line in Coconut source)
        return _coconut_tail_call_of(_whole)(_Fraction("{_coconut_format_0}.{_coconut_format_1}".format(_coconut_format_0=(whole), _coconut_format_1=(decimals))))  #173 (line in Coconut source)
    return int(whole)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_number)  #172 (line in Coconut source)


def _whole(x: _Fraction) -> _coconut.typing.Union[int, _Fraction]:  #176 (line in Coconut source)
    return int(x) if x.denominator == 1 else x  #176 (line in Coconut source)


# Extended and basic formats:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #176 (line in Coconut source)


class _coconut_union_FormatExtension(_coconut.union_base):  #182 (line in Coconut source)
    """
    data FormatExtension = ExtendedFormat | BasicFormat
    -- whether to separate fields, as in 2024-01-05 rather than 20240105
    """  #186 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ExtendedFormat], _coconut.typing.Type[BasicFormat]], ...]]'  #182 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormatExtension]]'  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        _coconut_union_variants = ('ExtendedFormat', 'BasicFormat')  #182 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FormatExtension'))(_coconut_union_FormatExtension)  #182 (line in Coconut source)
class ExtendedFormat(_coconut_union_FormatExtension, _coconut.collections.namedtuple("ExtendedFormat", ()), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

class BasicFormat(_coconut_union_FormatExtension, _coconut.collections.namedtuple("BasicFormat", ()), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ()  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)



if TYPE_CHECKING:  #182 (line in Coconut source)
    FormatExtension = ExtendedFormat | BasicFormat  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _coconut_union_FormatExtension.__union_variants__ = (ExtendedFormat, BasicFormat)  #182 (line in Coconut source)
    _coconut_union_FormatExtension.__union__ = _coconut_union_FormatExtension  #182 (line in Coconut source)
    FormatExtension = _coconut_union_FormatExtension  #182 (line in Coconut source)

if TYPE_CHECKING:  #191 (line in Coconut source)
    def _if_extended(ext: FormatExtension, separator: str) -> str:  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(ext: FormatExtension, separator: str) -> None:  #191 (line in Coconut source)
        if _coconut.isinstance(ext, ExtendedFormat) or _coconut.isinstance(ext, BasicFormat):  #191 (line in Coconut source)
            pass  #191 (line in Coconut source)
        else:  #191 (line in Coconut source)
            _coconut.match_must_be_total(ext)  #191 (line in Coconut source)

else:  #191 (line in Coconut source)
    @_coconut_match_params('1 ext, separator', {"ext": 'FormatExtension', "separator": 'str', "return": 'str'})  #191 (line in Coconut source)
    def _if_extended(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #191 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #191 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #191 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_2:  #193 (line in Coconut source)
            if TYPE_CHECKING or ((1 <= _coconut_match_args_len <= 2)) and (_coconut.isinstance(_coconut_match_args[0], ExtendedFormat)):  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_sentinel  #193 (line in Coconut source)
                if TYPE_CHECKING:  #193 (line in Coconut source)
                    separator = _coconut_sentinel  #193 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("separator" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #193 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("separator")  #193 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, ExtendedFormat):  #193 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, ExtendedFormat, 'ExtendedFormat', 0)  #193 (line in Coconut source)
                        _coconut_match_set_name_separator = _coconut_match_temp_25  #193 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #193 (line in Coconut source)
                            if not _coconut_match_kwargs:  #193 (line in Coconut source)
                                _coconut_match_check_2 = True  #193 (line in Coconut source)
                if _coconut_match_check_2:  #193 (line in Coconut source)
                    if _coconut_match_set_name_separator is not _coconut_sentinel:  #193 (line in Coconut source)
                        separator = _coconut_match_set_name_separator  #193 (line in Coconut source)

            if _coconut_match_check_2:  #193 (line in Coconut source)

                    return separator  #193 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], BasicFormat)):  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                if _coconut_match_args_len == 2:  #194 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #194 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, BasicFormat):  #194 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, BasicFormat, 'BasicFormat', 0)  #194 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #194 (line in Coconut source)
                            if not _coconut_match_kwargs:  #194 (line in Coconut source)
                                _coconut_match_check_2 = True  #194 (line in Coconut source)

            if _coconut_match_check_2:  #194 (line in Coconut source)

                    return ""  #194 (line in Coconut source)



        if _coconut_match_check_2 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _if_extended:', _coconut_match_args)  #191 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def formatReadPExtension(fmt: _coconut.typing.Callable[[FormatExtension], Format[T.Any]]) -> ReadP:  #197 (line in Coconut source)
    """
    formatReadPExtension :: (FormatExtension -> Format t) -> ReadP t
    -- parses either the extended or the basic format
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(ReadP)(lambda s, i: fmt(ExtendedFormat()).formatReadP.run(s, i) + fmt(BasicFormat()).formatReadP.run(s, i))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatReadPExtension)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def parseFormatExtension(fmt: _coconut.typing.Callable[[FormatExtension], Format[T.Any]], s: str) -> T.Any:  #205 (line in Coconut source)
    """
    parseFormatExtension :: MonadFail m => (FormatExtension -> Format t) -> String -> m t
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(formatParseM)(Format(lambda _: nothing, formatReadPExtension(fmt)), s)  #209 (line in Coconut source)


# Dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFormatExtension)  #205 (line in Coconut source)


def _calendar(year: Format, ext: FormatExtension) -> Format:  #215 (line in Coconut source)
    _coconut_where_dash_0 = _if_extended(ext, "-")  #219 (line in Coconut source)


    return _map(lambda ymd: fromGregorianValid(*ymd), toGregorian, _sequence(year, _coconut_where_dash_0, _number("", 2), _coconut_where_dash_0, _number("", 2)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calendar)  #215 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _ordinal(year: Format, ext: FormatExtension) -> Format:  #222 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda yd: fromOrdinalDateValid(*yd), toOrdinalDate, _sequence(year, _if_extended(ext, "-"), _number("", 3)))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordinal)  #222 (line in Coconut source)


def _week_date(year: Format, ext: FormatExtension) -> Format:  #226 (line in Coconut source)
    _coconut_where_dash_1 = _if_extended(ext, "-")  #230 (line in Coconut source)


#: yearFormat :: Format Integer
#: -- yyyy
    return _map(lambda ywd: fromWeekDateValid(*ywd), toWeekDate, _sequence(year, _coconut_where_dash_1 + "W", _number("", 2), _coconut_where_dash_1, _number("", 1)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_week_date)  #226 (line in Coconut source)


yearFormat: Format[int] = _number("-", 4)  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)

#: centuryFormat :: Format Integer
#: -- yy
centuryFormat: Format[int] = _number("-", 2)  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)

#: yearMonthFormat :: Format (Integer, Int)
#: -- yyyy-mm
yearMonthFormat: Format[(_coconut.typing.Tuple[int, int])] = _sequence(yearFormat, "-", _number("", 2))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def calendarFormat(ext: FormatExtension) -> Format[Day]:  #246 (line in Coconut source)
    """
    calendarFormat :: FormatExtension -> Format Day
    -- yyyy-mm-dd, or yyyymmdd
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_calendar)(yearFormat, ext)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(calendarFormat)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def ordinalDateFormat(ext: FormatExtension) -> Format[Day]:  #254 (line in Coconut source)
    """
    ordinalDateFormat :: FormatExtension -> Format Day
    -- yyyy-ddd, or yyyyddd
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_ordinal)(yearFormat, ext)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordinalDateFormat)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def weekDateFormat(ext: FormatExtension) -> Format[Day]:  #262 (line in Coconut source)
    """
    weekDateFormat :: FormatExtension -> Format Day
    -- yyyy-Www-d, or yyyyWwwd
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_week_date)(yearFormat, ext)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekDateFormat)  #262 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def weekFormat(ext: FormatExtension) -> Format[(_coconut.typing.Tuple[int, int])]:  #270 (line in Coconut source)
    """
    weekFormat :: FormatExtension -> Format (Year, WeekOfYear)
    -- yyyy-Www, or yyyyWww
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(yearFormat, _if_extended(ext, "-") + "W", _number("", 2))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weekFormat)  #270 (line in Coconut source)


yearWeekFormat = weekFormat  #278 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def expandedYearFormat(digits: int) -> Format[int]:  #281 (line in Coconut source)
    """
    expandedYearFormat :: Int -> Format Integer
    -- a year with a sign and any number of digits, such as +02024
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_number)("+-", digits)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedYearFormat)  #281 (line in Coconut source)


expandedCenturyFormat = expandedYearFormat  #289 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def expandedYearMonthFormat(digits: int) -> Format[(_coconut.typing.Tuple[int, int])]:  #292 (line in Coconut source)
    """
    expandedYearMonthFormat :: Int -> Format (Integer, Int)
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(expandedYearFormat(digits), "-", _number("", 2))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedYearMonthFormat)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def expandedCalendarFormat(digits: int, ext: FormatExtension) -> Format[Day]:  #299 (line in Coconut source)
    """
    expandedCalendarFormat :: Int -> FormatExtension -> Format Day
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(_calendar)(expandedYearFormat(digits), ext)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedCalendarFormat)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def expandedOrdinalDateFormat(digits: int, ext: FormatExtension) -> Format[Day]:  #306 (line in Coconut source)
    """
    expandedOrdinalDateFormat :: Int -> FormatExtension -> Format Day
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(_ordinal)(expandedYearFormat(digits), ext)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedOrdinalDateFormat)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def expandedWeekFormat(digits: int, ext: FormatExtension) -> Format[(_coconut.typing.Tuple[int, int])]:  #313 (line in Coconut source)
    """
    expandedWeekFormat :: Int -> FormatExtension -> Format (Year, WeekOfYear)
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(expandedYearFormat(digits), _if_extended(ext, "-") + "W", _number("", 2))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedWeekFormat)  #313 (line in Coconut source)


expandedYearWeekFormat = expandedWeekFormat  #320 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def expandedWeekDateFormat(digits: int, ext: FormatExtension) -> Format[Day]:  #323 (line in Coconut source)
    """
    expandedWeekDateFormat :: Int -> FormatExtension -> Format Day
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(_week_date)(expandedYearFormat(digits), ext)  #327 (line in Coconut source)


# Times:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandedWeekDateFormat)  #323 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def isoMakeTimeOfDayValid(hour: int, minute: int, sec: T.Any) -> Maybe[TimeOfDay]:  #333 (line in Coconut source)
    """
    isoMakeTimeOfDayValid :: Int -> Int -> Pico -> Maybe TimeOfDay
    -- like makeTimeOfDayValid, but allows 24:00:00
    """  #337 (line in Coconut source)
    if (hour, minute, sec) == (24, 0, 0):  #338 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TimeOfDay(24, 0, 0))  #338 (line in Coconut source)
    return _coconut_tail_call_of(makeTimeOfDayValid)(hour, minute, sec)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isoMakeTimeOfDayValid)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _time_from_minutes(hour: int, minutes: T.Any) -> Maybe[TimeOfDay]:  #341 (line in Coconut source)
    return _coconut_tail_call_of(isoMakeTimeOfDayValid)(hour, _math.floor(minutes), _whole(_Fraction(minutes) % 1 * 60))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time_from_minutes)  #341 (line in Coconut source)


def timeOfDayFormat(ext: FormatExtension) -> Format[TimeOfDay]:  #345 (line in Coconut source)
    """
    timeOfDayFormat :: FormatExtension -> Format TimeOfDay
    -- hh:mm:ss[.ss], or hhmmss[.ss]
    """  #349 (line in Coconut source)
    _coconut_where_colon_0 = _if_extended(ext, ":")  #355 (line in Coconut source)


    return _map(lambda hms: isoMakeTimeOfDayValid(*hms), lambda tod: (tod.todHour, tod.todMin, tod.todSec), _sequence(_number("", 2), _coconut_where_colon_0, _number("", 2), _coconut_where_colon_0, _number("", 2, True)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayFormat)  #345 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def hourMinuteFormat(ext: FormatExtension) -> Format[TimeOfDay]:  #358 (line in Coconut source)
    """
    hourMinuteFormat :: FormatExtension -> Format TimeOfDay
    -- hh:mm[.mm], or hhmm[.mm]
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda hm: _time_from_minutes(*hm), lambda tod: (tod.todHour, tod.todMin + _Fraction(tod.todSec) / 60), _sequence(_number("", 2), _if_extended(ext, ":"), _number("", 2, True)))  #363 (line in Coconut source)


#: hourFormat :: Format TimeOfDay
#: -- hh[.hh]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hourMinuteFormat)  #358 (line in Coconut source)


hourFormat: Format[TimeOfDay] = _map(lambda hours: _time_from_minutes(_math.floor(hours), _Fraction(hours) % 1 * 60), lambda tod: tod.todHour + (tod.todMin + _Fraction(tod.todSec) / 60) / 60, _number("", 2, True))  #372 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #372 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def withTimeDesignator(fmt: Format[_coconut_typevar_A_2]) -> Format[_coconut_typevar_A_2]:  #379 (line in Coconut source)
    """
    withTimeDesignator :: Format t -> Format t
    -- Tx
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(_around)("T", fmt, "")  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTimeDesignator)  #379 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #387 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def withUTCDesignator(fmt: Format[_coconut_typevar_A_3]) -> Format[_coconut_typevar_A_3]:  #387 (line in Coconut source)
    """
    withUTCDesignator :: Format t -> Format t
    -- xZ
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(_around)("", fmt, "Z")  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withUTCDesignator)  #387 (line in Coconut source)


_sign: Format[int] = Format(lambda x: Just("-" if x < 0 else "+"), _read_sign("+-"))  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def timeOffsetFormat(ext: FormatExtension) -> Format[TimeZone]:  #398 (line in Coconut source)
    """
    timeOffsetFormat :: FormatExtension -> Format TimeZone
    -- +hh:mm, or +hhmm
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda parts: Just(minutesToTimeZone(parts[0] * (parts[1] * 60 + parts[2]))), lambda tz: (tz.timeZoneMinutes, *divmod(abs(tz.timeZoneMinutes), 60)), _sequence(_sign, _number("", 2), _if_extended(ext, ":"), _number("", 2)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOffsetFormat)  #398 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #410 (line in Coconut source)

@_coconut_tco  #410 (line in Coconut source)
def timeAndOffsetFormat(fmt: Format[_coconut_typevar_A_4], ext: FormatExtension) -> Format[(_coconut.typing.Tuple[_coconut_typevar_A_4, TimeZone])]:  #410 (line in Coconut source)
    """
    timeAndOffsetFormat :: Format t -> FormatExtension -> Format (t, TimeZone)
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(fmt, timeOffsetFormat(ext))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeAndOffsetFormat)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def timeOfDayAndOffsetFormat(ext: FormatExtension) -> Format[(_coconut.typing.Tuple[TimeOfDay, TimeZone])]:  #417 (line in Coconut source)
    """
    timeOfDayAndOffsetFormat :: FormatExtension -> Format (TimeOfDay, TimeZone)
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(timeAndOffsetFormat)(timeOfDayFormat(ext), ext)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeOfDayAndOffsetFormat)  #417 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #424 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def dayAndTimeFormat(day: Format[_coconut_typevar_A_5], time: Format[_coconut_typevar_B_0]) -> Format[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_0])]:  #424 (line in Coconut source)
    """
    dayAndTimeFormat :: Format day -> Format time -> Format (day, time)
    -- xTy
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(day, "T", time)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dayAndTimeFormat)  #424 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def localTimeFormat(day: Format[Day], time: Format[TimeOfDay]) -> Format[LocalTime]:  #432 (line in Coconut source)
    """
    localTimeFormat :: Format Day -> Format TimeOfDay -> Format LocalTime
    -- xTy
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda dt: Just(LocalTime(*dt)), lambda t: (t.localDay, t.localTimeOfDay), _sequence(day, "T", time))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeFormat)  #432 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def zonedTimeFormat(day: Format[Day], time: Format[TimeOfDay], ext: FormatExtension) -> Format[ZonedTime]:  #440 (line in Coconut source)
    """
    zonedTimeFormat :: Format Day -> Format TimeOfDay -> FormatExtension -> Format ZonedTime
    -- xTy+hh:mm, or xTy+hhmm
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda tz: Just(ZonedTime(*tz)), lambda t: (t.zonedTimeToLocalTime, t.zonedTimeZone), timeAndOffsetFormat(localTimeFormat(day, time), ext))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zonedTimeFormat)  #440 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def utcTimeFormat(day: Format[Day], time: Format[TimeOfDay]) -> Format[UTCTime]:  #452 (line in Coconut source)
    """
    utcTimeFormat :: Format Day -> Format TimeOfDay -> Format UTCTime
    -- xTyZ
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(_map)(lambda t: Just(localTimeToUTC(utc, t)), _coconut_partial(utcToLocalTime, utc), withUTCDesignator(localTimeFormat(day, time)))  #457 (line in Coconut source)


# Lengths of time and intervals:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcTimeFormat)  #452 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def _designated(number: Format, letter: str) -> Format:  #465 (line in Coconut source)
    """A number and the letter that says what it counts, left out if it's 0."""  #466 (line in Coconut source)
    return _coconut_tail_call_of(_omitting)(0, _around("", number, letter))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_designated)  #465 (line in Coconut source)


_integer: Format[int] = _number("-", None)  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #470 (line in Coconut source)
_days_parts: T.List[Format] = [_designated(_integer, letter) for letter in "YMWD"]  #471 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #471 (line in Coconut source)
_time_part: Format = _omitting((0, 0, 0), _sequence("T", _designated(_integer, "H"), _designated(_integer, "M"), _designated(_number("-", None, True), "S")))  #472 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #472 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _duration(to: _coconut.typing.Callable[[T.Any], T.Any], from_: _coconut.typing.Callable[[T.Any], T.Any], fmt: Format) -> Format:  #480 (line in Coconut source)
    """P and then fmt, or 0D if fmt has nothing to show."""  #481 (line in Coconut source)
    return _coconut_tail_call_of(_around)("P", Format(lambda x: (fmap)(_coconut_complex_partial(_coconut_bool_or, {1: "0D"}, 2, ()), fmt.formatShowM(from_(x))), (fmap)(to, fmt.formatReadP)), "")  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_duration)  #480 (line in Coconut source)


def _split_time(t: NominalDiffTime) -> (_coconut.typing.Tuple[int, (_coconut.typing.Tuple[int, int, _Fraction])]):  #489 (line in Coconut source)
    """The days, hours, minutes, and seconds in t."""  #490 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_in_day_0 = quotRem(t.picoseconds, 86400 * _PICO)  #492 (line in Coconut source)
    _coconut_where_hours_0, _coconut_where_in_hour_0 = quotRem(_coconut_where_in_day_0, 3600 * _PICO)  #493 (line in Coconut source)
    _coconut_where_minutes_0, _coconut_where_pico_1 = quotRem(_coconut_where_in_hour_0, 60 * _PICO)  #494 (line in Coconut source)


    return (_coconut_where_days_0, (_coconut_where_hours_0, _coconut_where_minutes_0, _Fraction(_coconut_where_pico_1, _PICO)))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_time)  #489 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def _join_time(days: int, hours: int, minutes: int, seconds: T.Any) -> NominalDiffTime:  #497 (line in Coconut source)
    return _coconut_tail_call_of(NominalDiffTime)(((days * 24 + hours) * 60 + minutes) * 60 * _PICO + _to_pico(seconds))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join_time)  #497 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #501 (line in Coconut source)

def _days_and_time(months: int, days: int, hms: _coconut_typevar_A_6) -> (_coconut.typing.Tuple[CalendarDiffDays, _coconut_typevar_A_6]):  #501 (line in Coconut source)
    return (CalendarDiffDays(months, days), hms)  #501 (line in Coconut source)


#: durationDaysFormat :: Format CalendarDiffDays
#: -- PyYmMdD (leaving out what's 0), and also parses wW for weeks
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_days_and_time)  #501 (line in Coconut source)


durationDaysFormat: Format[CalendarDiffDays] = _duration(lambda ymwd: CalendarDiffDays(ymwd[0] * 12 + ymwd[1], ymwd[2] * 7 + ymwd[3]), lambda d: (*quotRem(d.cdMonths, 12), 0, d.cdDays), _sequence(*_days_parts))  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #506 (line in Coconut source)

#: durationTimeFormat :: Format CalendarDiffTime
#: -- PyYmMdDThHmMs[.ss]S (leaving out what's 0)
durationTimeFormat: Format[CalendarDiffTime] = _duration(lambda parts: CalendarDiffTime(parts[0] * 12 + parts[1], _join_time(parts[2] * 7 + parts[3], *parts[4])), lambda d: (*quotRem(d.ctMonths, 12), 0, *_split_time(d.ctTime)), _sequence(*(_days_parts + [_time_part,])))  #514 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #514 (line in Coconut source)


def alternativeDurationDaysFormat(ext: FormatExtension) -> Format[CalendarDiffDays]:  #521 (line in Coconut source)
    """
    alternativeDurationDaysFormat :: FormatExtension -> Format CalendarDiffDays
    -- Pyyyy-mm-dd, or Pyyyymmdd
    """  #525 (line in Coconut source)
    _coconut_where_dash_2 = _if_extended(ext, "-")  #531 (line in Coconut source)


    return _map(lambda ymd: Just(CalendarDiffDays(ymd[0] * 12 + ymd[1], ymd[2])), lambda d: (*quotRem(d.cdMonths, 12), d.cdDays), _sequence("P", _number("", 4), _coconut_where_dash_2, _number("", 2), _coconut_where_dash_2, _number("", 2)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternativeDurationDaysFormat)  #521 (line in Coconut source)


def alternativeDurationTimeFormat(ext: FormatExtension) -> Format[CalendarDiffTime]:  #534 (line in Coconut source)
    """
    alternativeDurationTimeFormat :: FormatExtension -> Format CalendarDiffTime
    -- Pyyyy-mm-ddThh:mm:ss[.ss], or PyyyymmddThhmmss[.ss]
    """  #538 (line in Coconut source)
    _coconut_where_colon_1 = _if_extended(ext, ":")  #544 (line in Coconut source)
    _coconut_where_hms_format_0 = _sequence(_number("", 2), _coconut_where_colon_1, _number("", 2), _coconut_where_colon_1, _number("", 2, True))  #545 (line in Coconut source)


    return _map(lambda parts: Just(CalendarDiffTime(parts[0].cdMonths, _join_time(parts[0].cdDays, *parts[1]))), lambda d: _days_and_time(d.ctMonths, *_split_time(d.ctTime)), _sequence(alternativeDurationDaysFormat(ext), "T", _coconut_where_hms_format_0))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alternativeDurationTimeFormat)  #534 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #539 (line in Coconut source)
def intervalFormat(start: Format[_coconut_typevar_A_7], end: Format[_coconut_typevar_B_1]) -> Format[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_1])]:  #548 (line in Coconut source)
    """
    intervalFormat :: Format a -> Format b -> Format (a, b)
    -- x/y
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)(start, "/", end)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intervalFormat)  #548 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #556 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #556 (line in Coconut source)

@_coconut_tco  #556 (line in Coconut source)
def recurringIntervalFormat(start: Format[_coconut_typevar_A_8], end: Format[_coconut_typevar_B_2]) -> Format[(_coconut.typing.Tuple[int, _coconut_typevar_A_8, _coconut_typevar_B_2])]:  #556 (line in Coconut source)
    """
    recurringIntervalFormat :: Format a -> Format b -> Format (Int, a, b)
    -- Rn/x/y
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)("R", _integer, "/", start, "/", end)  #561 (line in Coconut source)


# Each type's usual format:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(recurringIntervalFormat)  #556 (line in Coconut source)


_extended = ExtendedFormat()  #566 (line in Coconut source)
_iso_formats: T.Dict[T.Any, Format[T.Any]] = {Day: calendarFormat(_extended), TimeOfDay: timeOfDayFormat(_extended), LocalTime: localTimeFormat(calendarFormat(_extended), timeOfDayFormat(_extended)), ZonedTime: zonedTimeFormat(calendarFormat(_extended), timeOfDayFormat(_extended), _extended), UTCTime: utcTimeFormat(calendarFormat(_extended), timeOfDayFormat(_extended)), TimeZone: timeOffsetFormat(_extended), CalendarDiffDays: durationDaysFormat, CalendarDiffTime: durationTimeFormat}  #567 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #567 (line in Coconut source)


if TYPE_CHECKING:  #579 (line in Coconut source)
    def iso8601Format(tp: T.Any) -> Format[T.Any]:  #579 (line in Coconut source)
        """
    iso8601Format :: ISO8601 t => Format t
    -- the usual format of the type tp: Day, TimeOfDay, LocalTime, ZonedTime,
    --  UTCTime, TimeZone, CalendarDiffDays, or CalendarDiffTime
    """  #579 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #579 (line in Coconut source)
else:  #579 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'Format[T.Any]'})  #579 (line in Coconut source)
    def iso8601Format(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #579 (line in Coconut source)
        """
    iso8601Format :: ISO8601 t => Format t
    -- the usual format of the type tp: Day, TimeOfDay, LocalTime, ZonedTime,
    --  UTCTime, TimeZone, CalendarDiffDays, or CalendarDiffTime
    """  #579 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #579 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #579 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #579 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #579 (line in Coconut source)
        if TYPE_CHECKING:  #579 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #579 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #579 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #579 (line in Coconut source)
        if not _coconut_match_check_3:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #586 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #586 (line in Coconut source)
            if TYPE_CHECKING:  #586 (line in Coconut source)
                tp = _coconut_sentinel  #586 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #586 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_29  #586 (line in Coconut source)
                if not _coconut_match_kwargs:  #586 (line in Coconut source)
                    _coconut_match_check_3 = True  #586 (line in Coconut source)
            if _coconut_match_check_3:  #586 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #586 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #586 (line in Coconut source)
            if _coconut_match_check_3 and not (unalias(tp) in _iso_formats):  #586 (line in Coconut source)
                _coconut_match_check_3 = False  #586 (line in Coconut source)

            if _coconut_match_check_3:  #586 (line in Coconut source)

                    if TYPE_CHECKING:  #586 (line in Coconut source)
                        assert unalias(tp) in _iso_formats  #586 (line in Coconut source)
                    return _iso_formats[unalias(tp)]  #586 (line in Coconut source)

        if not _coconut_match_check_3:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #587 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #587 (line in Coconut source)
            if TYPE_CHECKING:  #587 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #587 (line in Coconut source)
                tp = _coconut_sentinel  #587 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #587 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_30  #587 (line in Coconut source)
                if not _coconut_match_kwargs:  #587 (line in Coconut source)
                    _coconut_match_check_3 = True  #587 (line in Coconut source)
            if _coconut_match_check_3:  #587 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #587 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #587 (line in Coconut source)

            if _coconut_match_check_3:  #587 (line in Coconut source)

                    raise TypeError("iso8601Format: no ISO 8601 format for {_coconut_format_0!r}".format(_coconut_format_0=(tp)))  #588 (line in Coconut source)



        if _coconut_match_check_3 is False:  #579 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def iso8601Format:', _coconut_match_args)  #579 (line in Coconut source)




@_coconut_tco  #591 (line in Coconut source)
def iso8601Show(t: T.Any) -> str:  #591 (line in Coconut source)
    """
    iso8601Show :: ISO8601 t => t -> String
    -- e.g. 2024-01-05, 12:30:00.5, 2024-01-05T12:30:00Z, 2024-01-05T12:30:00+01:00, P1M2D
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(formatShow)(iso8601Format(type(t)), t)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601Show)  #591 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def iso8601ParseM(tp: T.Any, s: str) -> T.Any:  #599 (line in Coconut source)
    """
    iso8601ParseM :: (MonadFail m, ISO8601 t) => String -> m t
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(formatParseM)(iso8601Format(tp), s)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso8601ParseM)  #599 (line in Coconut source)


__all__ = ["Format", "MkFormat", "formatShowM", "formatShow", "formatReadP", "formatParseM", "iso8601Format", "iso8601Show", "iso8601ParseM", "FormatExtension", "ExtendedFormat", "BasicFormat", "formatReadPExtension", "parseFormatExtension", "calendarFormat", "yearMonthFormat", "yearFormat", "centuryFormat", "expandedCalendarFormat", "expandedYearMonthFormat", "expandedYearFormat", "expandedCenturyFormat", "ordinalDateFormat", "expandedOrdinalDateFormat", "weekDateFormat", "weekFormat", "yearWeekFormat", "expandedWeekDateFormat", "expandedWeekFormat", "expandedYearWeekFormat", "timeOfDayFormat", "hourMinuteFormat", "hourFormat", "withTimeDesignator", "withUTCDesignator", "timeOffsetFormat", "timeOfDayAndOffsetFormat", "localTimeFormat", "zonedTimeFormat", "utcTimeFormat", "dayAndTimeFormat", "timeAndOffsetFormat", "durationDaysFormat", "durationTimeFormat", "alternativeDurationDaysFormat", "alternativeDurationTimeFormat", "intervalFormat", "recurringIntervalFormat", "isoMakeTimeOfDayValid"]  #606 (line in Coconut source)
