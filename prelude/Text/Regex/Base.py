#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f0b35b4

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Text/Regex/Base.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Regex.Base (the regex-base package): what the regular expression
modules, Text.Regex.TDFA, Text.Regex.Posix, and Text.Regex.PCRE, have in
common.

In Haskell, the type of a =~ b decides what it gives. Here it's a MatchResult,
which can be used as any of them:

    if "key = 12" =~ "[0-9]+": ...               # Bool
    ("key = 12" =~ "[0-9]+").mrMatch == "12"
    before, m, after, groups = "key = 12" =~ "([a-z]+) *="
    getAllTextMatches("1, 2, 34" =~ "[0-9]+") == ["1", "2", "34"]
    match(makeRegex("[0-9]+"), "1, 2, 34", int) == 3

A string is a str, or bytes, whose offsets are in bytes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.classes import fail  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import error  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Data.Array import Array  #22 (line in Coconut source)
from prelude.Data.Array import elems  #22 (line in Coconut source)
from prelude.Data.Array import listArray  #22 (line in Coconut source)

#: type MatchOffset = Int
if TYPE_CHECKING:  #25 (line in Coconut source)
    MatchOffset: _coconut.typing.TypeAlias = 'int'  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    MatchOffset = _coconut_type_alias('MatchOffset', 'int', _coconut.globals())  #25 (line in Coconut source)

#: type MatchLength = Int
if TYPE_CHECKING:  #27 (line in Coconut source)
    MatchLength: _coconut.typing.TypeAlias = 'int'  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    MatchLength = _coconut_type_alias('MatchLength', 'int', _coconut.globals())  #27 (line in Coconut source)

#: type MatchArray = Array Int (MatchOffset, MatchLength)
#: -- where the whole match is, at 0, and each group; (-1, 0) for a group that
#: --  isn't part of the match
if TYPE_CHECKING:  #31 (line in Coconut source)
    MatchArray: _coconut.typing.TypeAlias = 'Array[(_coconut.typing.Tuple[int, int])]'  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    MatchArray = _coconut_type_alias('MatchArray', 'Array[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #31 (line in Coconut source)

#: type MatchText source = Array Int (source, (MatchOffset, MatchLength))
if TYPE_CHECKING:  #33 (line in Coconut source)
    MatchText: _coconut.typing.TypeAlias = 'Array[(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])]'  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    MatchText = _coconut_type_alias('MatchText', 'Array[(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[int, int])])]', _coconut.globals())  #33 (line in Coconut source)



class RegexLike(T.Protocol):  #36 (line in Coconut source)
    """
    class Extract source => RegexLike regex source
    -- a compiled regular expression: its __spans__(source) method gives where
    --  each match starts and ends, followed by where each group in it does
    --  (or None)
    """  #42 (line in Coconut source)
    def __spans__(self, source: T.Any, /) -> _coconut.typing.Iterable[T.Any]:  #43 (line in Coconut source)
        ...  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def _array(xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> Array[_coconut_typevar_A_0]:  #46 (line in Coconut source)
    return _coconut_tail_call_of(listArray)((0, len(xs) - 1), xs)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array)  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _match_array(spans: T.Any) -> Array[(_coconut.typing.Tuple[int, int])]:  #49 (line in Coconut source)
    return _coconut_tail_call_of(_array)([(-1, 0) if span is None else (span[0], span[1] - span[0]) for span in spans])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match_array)  #49 (line in Coconut source)


def matchAll(regex: RegexLike, source: T.Any) -> T.List[Array[(_coconut.typing.Tuple[int, int])]]:  #53 (line in Coconut source)
    """
    matchAll :: RegexLike regex source => regex -> source -> [MatchArray]
    -- every match, from left to right; none of them overlap
    """  #57 (line in Coconut source)
    return [_match_array(spans) for spans in regex.__spans__(source)]  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAll)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def matchOnce(regex: RegexLike, source: T.Any) -> Maybe[Array[(_coconut.typing.Tuple[int, int])]]:  #61 (line in Coconut source)
    """
    matchOnce :: RegexLike regex source => regex -> source -> Maybe MatchArray
    -- the first match
    """  #65 (line in Coconut source)
    _coconut_case_match_to_0 = next(iter(regex.__spans__(source)), None)  #66 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #67 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #67 (line in Coconut source)
        _coconut_case_match_check_0 = True  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
        return nothing  #67 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #68 (line in Coconut source)
    spans = _coconut_case_match_to_0  #68 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_match_array(spans))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchOnce)  #61 (line in Coconut source)


def matchCount(regex: RegexLike, source: T.Any) -> int:  #71 (line in Coconut source)
    """
    matchCount :: RegexLike regex source => regex -> source -> Int
    """  #74 (line in Coconut source)
    return sum((1 for _ in regex.__spans__(source)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchCount)  #71 (line in Coconut source)


def matchTest(regex: RegexLike, source: T.Any) -> bool:  #78 (line in Coconut source)
    """
    matchTest :: RegexLike regex source => regex -> source -> Bool
    """  #81 (line in Coconut source)
    return next(iter(regex.__spans__(source)), None) is not None  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchTest)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _texts(source: T.Any, places: Array[(_coconut.typing.Tuple[int, int])]) -> T.Any:  #85 (line in Coconut source)
    return _coconut_tail_call_of(_array)([(extract(place, source), place) for place in elems(places)])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_texts)  #85 (line in Coconut source)


def matchAllText(regex: RegexLike, source: T.Any) -> T.List[Array[T.Any]]:  #89 (line in Coconut source)
    """
    matchAllText :: RegexLike regex source => regex -> source -> [MatchText source]
    -- matchAll, with the text of each match and group
    """  #93 (line in Coconut source)
    return [_texts(source, places) for places in matchAll(regex, source)]  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAllText)  #89 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def matchOnceText(regex: RegexLike, source: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]:  #97 (line in Coconut source)
    """
    matchOnceText :: RegexLike regex source
                  => regex -> source -> Maybe (source, MatchText source, source)
    -- the first match, with what's before and after it
    """  #102 (line in Coconut source)
    _coconut_case_match_to_1 = next(iter(regex.__spans__(source)), None)  #103 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #104 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #104 (line in Coconut source)
        _coconut_case_match_check_1 = True  #104 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
        return nothing  #104 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #105 (line in Coconut source)
            _coconut_match_set_name_spans = _coconut_sentinel  #105 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #105 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_sentinel  #105 (line in Coconut source)
            spans = _coconut_sentinel  #105 (line in Coconut source)
            start = _coconut_sentinel  #105 (line in Coconut source)
            end = _coconut_sentinel  #105 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable)):  #105 (line in Coconut source)
            _coconut_match_set_name_spans = _coconut_case_match_to_1  #105 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_1)  #105 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 1:  #105 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #105 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #105 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_1[0]  #105 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_1[1]  #105 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[1:]  #105 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #105 (line in Coconut source)
        if _coconut_case_match_check_1:  #105 (line in Coconut source)
            spans = _coconut_match_set_name_spans  #105 (line in Coconut source)
            start = _coconut_match_set_name_start  #105 (line in Coconut source)
            end = _coconut_match_set_name_end  #105 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #105 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(start, end), *_] as spans =\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #105 (line in Coconut source)
            return _coconut_tail_call_of(Just)((before(start, source), _texts(source, _match_array(spans)), after(end, source)))  #106 (line in Coconut source)


# Extract:


    raise _coconut_MatchError('match next(iter(regex.__spans__(source)), None):', _coconut_case_match_to_1)  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchOnceText)  #97 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #112 (line in Coconut source)

def before(n: int, source: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #112 (line in Coconut source)
    """
    before :: Extract source => Int -> source -> source
    """  #115 (line in Coconut source)
    return source[:max(n, 0)]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(before)  #112 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", 'str', 'bytes', infer_variance=True)  #119 (line in Coconut source)

def after(n: int, source: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #119 (line in Coconut source)
    """
    after :: Extract source => Int -> source -> source
    """  #122 (line in Coconut source)
    return source[max(n, 0):]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(after)  #119 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", 'str', 'bytes', infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def extract(place: (_coconut.typing.Tuple[int, int]), source: _coconut_typevar_S_2) -> _coconut_typevar_S_2:  #126 (line in Coconut source)
    """
    extract :: Extract source => (Int, Int) -> source -> source
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(before)(place[1], after(place[0], source))  #130 (line in Coconut source)


# The results of a match:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #126 (line in Coconut source)


class MatchResult():  #136 (line in Coconut source)
    """
    data MatchResult a = MR
        {mrBefore :: a, mrMatch :: a, mrAfter :: a, mrSubList :: [a], mrSubs :: Array Int a}
    -- the first match of a regular expression: true if there is one, and
    --  otherwise mrBefore is all of the source. As a sequence it's Haskell's
    --  (before, match, after, groups)
    """  #143 (line in Coconut source)

    def __init__(self, regex: RegexLike, source: T.Any) -> None:  #145 (line in Coconut source)
        self.regex = regex  # NOQA (setting the fields of a new object)  #146 (line in Coconut source)
        self.source = source  # NOQA (setting the fields of a new object)  #147 (line in Coconut source)
        self._found = matchOnceText(regex, source)  # NOQA (setting the fields of a new object)  #148 (line in Coconut source)


    def _part(self, i: int, default: T.Any) -> T.Any:  #150 (line in Coconut source)
        _coconut_case_match_to_2 = self._found  #151 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut_sentinel  #152 (line in Coconut source)
            parts = _coconut_sentinel  #152 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #152 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  #152 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #152 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_3[0]  #152 (line in Coconut source)
                _coconut_case_match_check_2 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_2:  #152 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #152 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #152 (line in Coconut source)
            return parts[i]  #152 (line in Coconut source)
        return default  #153 (line in Coconut source)


    @property  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def mrBefore(self) -> T.Any:  #156 (line in Coconut source)
        return _coconut_tail_call_of(self._part)(0, self.source)  #156 (line in Coconut source)


    @property  #158 (line in Coconut source)
    def mrMatch(self) -> T.Any:  #159 (line in Coconut source)
        return self._texts()[0] if self else self.source[:0]  #159 (line in Coconut source)


    @property  #161 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def mrAfter(self) -> T.Any:  #162 (line in Coconut source)
        return _coconut_tail_call_of(self._part)(2, self.source[:0])  #162 (line in Coconut source)


    @property  #164 (line in Coconut source)
    def mrSubList(self) -> T.List[T.Any]:  #165 (line in Coconut source)
        return self._texts()[1:]  #165 (line in Coconut source)


    @property  #167 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def mrSubs(self) -> Array[T.Any]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(_array)(self._texts())  #168 (line in Coconut source)


    def _texts(self) -> T.List[T.Any]:  #170 (line in Coconut source)
        return [text for text, _ in elems(self._part(1, _array([])))]  #170 (line in Coconut source)


    def __bool__(self) -> bool:  #172 (line in Coconut source)
        return self._found != nothing  #172 (line in Coconut source)


    def __iter__(self) -> T.Iterator[T.Any]:  #174 (line in Coconut source)
        return iter((self.mrBefore, self.mrMatch, self.mrAfter, self.mrSubList))  #174 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #176 (line in Coconut source)
        return (isinstance)(other, MatchResult) and tuple(self) == tuple(other)  #176 (line in Coconut source)


    def __hash__(self) -> int:  #178 (line in Coconut source)
        return hash((self.mrBefore, self.mrMatch, self.mrAfter))  #178 (line in Coconut source)


    def __repr__(self) -> str:  #180 (line in Coconut source)
        return "MR {{mrBefore = {_coconut_format_0!r}, mrMatch = {_coconut_format_1!r}, mrAfter = {_coconut_format_2!r}, mrSubList = {_coconut_format_3!r}}}".format(_coconut_format_0=(self.mrBefore), _coconut_format_1=(self.mrMatch), _coconut_format_2=(self.mrAfter), _coconut_format_3=(self.mrSubList))  #181 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #181 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def match(regex: RegexLike, source: T.Any, tp: T.Any=MatchResult) -> T.Any:  #184 (line in Coconut source)
    """
    match :: RegexContext regex source target => regex -> source -> target
    -- target is tp: a MatchResult, or bool; int, for the number of matches;
    --  str or bytes, for the text of the first ("" if there's none); or list,
    --  for the texts of every match, each followed by those of its groups
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_as)(tp, regex, source)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  #184 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def matchM(regex: RegexLike, source: T.Any, tp: T.Any=MatchResult) -> T.Any:  #194 (line in Coconut source)
    """
    matchM :: (RegexContext regex source target, MonadFail m) => regex -> source -> m target
    -- match, but it fails if there's no match
    """  #198 (line in Coconut source)
    if matchTest(regex, source):  #199 (line in Coconut source)
        return _coconut_tail_call_of(pure)(match(regex, source, tp))  #199 (line in Coconut source)
    return _coconut_tail_call_of(fail)("regex failed to match")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchM)  #194 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _as(tp: T.Any, regex: RegexLike, source: T.Any) -> T.Any:  #202 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('0 tp, regex, source', {"tp": 'T.Any', "regex": 'RegexLike', "source": 'T.Any', "return": 'T.Any'})  #203 (line in Coconut source)
    def _as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #202 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #204 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #204 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #204 (line in Coconut source)
                tp = _coconut_sentinel  #204 (line in Coconut source)
                regex = _coconut_sentinel  #204 (line in Coconut source)
                source = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #204 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #204 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #204 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #204 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_5  #204 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_6  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #204 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #204 (line in Coconut source)
                source = _coconut_match_set_name_source  #204 (line in Coconut source)
                if tp is MatchResult:  #204 (line in Coconut source)

                    return MatchResult(regex, source)  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_0 = False  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #205 (line in Coconut source)
                tp = _coconut_sentinel  #205 (line in Coconut source)
                regex = _coconut_sentinel  #205 (line in Coconut source)
                source = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #205 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #205 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_8  #205 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_9  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #205 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #205 (line in Coconut source)
                source = _coconut_match_set_name_source  #205 (line in Coconut source)
                if tp is bool:  #205 (line in Coconut source)

                    return _coconut_tail_call_of(matchTest)(regex, source)  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_0 = False  #205 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #206 (line in Coconut source)
                tp = _coconut_sentinel  #206 (line in Coconut source)
                regex = _coconut_sentinel  #206 (line in Coconut source)
                source = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #206 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #206 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #206 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #206 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_11  #206 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_12  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #206 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #206 (line in Coconut source)
                source = _coconut_match_set_name_source  #206 (line in Coconut source)
                if tp is int:  #206 (line in Coconut source)

                    return _coconut_tail_call_of(matchCount)(regex, source)  #206 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_0 = False  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #207 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #207 (line in Coconut source)
                tp = _coconut_sentinel  #207 (line in Coconut source)
                regex = _coconut_sentinel  #207 (line in Coconut source)
                source = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #207 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #207 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #207 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #207 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_14  #207 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_15  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #207 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #207 (line in Coconut source)
                source = _coconut_match_set_name_source  #207 (line in Coconut source)
                if tp in (str, bytes):  #207 (line in Coconut source)

                    return MatchResult(regex, source).mrMatch  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_0 = False  #207 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #208 (line in Coconut source)
                tp = _coconut_sentinel  #208 (line in Coconut source)
                regex = _coconut_sentinel  #208 (line in Coconut source)
                source = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("regex" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("source" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #208 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("regex")  #208 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("source")  #208 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_16  #208 (line in Coconut source)
                _coconut_match_set_name_regex = _coconut_match_temp_17  #208 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_18  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #208 (line in Coconut source)
                regex = _coconut_match_set_name_regex  #208 (line in Coconut source)
                source = _coconut_match_set_name_source  #208 (line in Coconut source)
                if (T.get_origin(tp) or tp) is list:  #208 (line in Coconut source)

                    return [[text for text, _ in elems(texts)] for texts in matchAllText(regex, source)]  #209 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_0 = False  #208 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #210 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #210 (line in Coconut source)
                tp = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #210 (line in Coconut source)

                return _coconut_tail_call_of(error)("Text.Regex: a match can't be given as {_coconut_format_0!r}".format(_coconut_format_0=(tp)))  #210 (line in Coconut source)



        if _coconut_match_check_0 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as:', _coconut_match_args)  #202 (line in Coconut source)




def getAllTextMatches(result: MatchResult) -> T.List[T.Any]:  #213 (line in Coconut source)
    """
    getAllTextMatches :: AllTextMatches [] String -> [String]
    -- the text of every match
    """  #217 (line in Coconut source)
    return [extract(place, result.source) for place in getAllMatches(result)]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllTextMatches)  #213 (line in Coconut source)


def getAllMatches(result: MatchResult) -> T.List[(_coconut.typing.Tuple[int, int])]:  #221 (line in Coconut source)
    """
    getAllMatches :: AllMatches [] (MatchOffset, MatchLength) -> [(MatchOffset, MatchLength)]
    -- where every match is
    """  #225 (line in Coconut source)
    return [elems(places)[0] for places in matchAll(result.regex, result.source)]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllMatches)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def getAllTextSubmatches(result: MatchResult) -> T.List[T.Any]:  #229 (line in Coconut source)
    """
    getAllTextSubmatches :: AllTextSubmatches [] String -> [String]
    -- the text of the first match and of each of its groups, if there is one
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(elems)(result.mrSubs)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllTextSubmatches)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def getAllSubmatches(result: MatchResult) -> T.List[(_coconut.typing.Tuple[int, int])]:  #237 (line in Coconut source)
    """
    getAllSubmatches :: AllSubmatches [] (MatchOffset, MatchLength) -> [(MatchOffset, MatchLength)]
    -- where the first match and each of its groups are, if there is one
    """  #241 (line in Coconut source)
    _coconut_case_match_to_3 = matchOnce(result.regex, result.source)  #242 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_match_set_name_places = _coconut_sentinel  #243 (line in Coconut source)
        places = _coconut_sentinel  #243 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just):  #243 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  #243 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #243 (line in Coconut source)
            _coconut_match_set_name_places = _coconut_match_temp_19[0]  #243 (line in Coconut source)
            _coconut_case_match_check_3 = True  #243 (line in Coconut source)
    if _coconut_case_match_check_3:  #243 (line in Coconut source)
        places = _coconut_match_set_name_places  #243 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #243 (line in Coconut source)
        return _coconut_tail_call_of(elems)(places)  #243 (line in Coconut source)
    return []  #244 (line in Coconut source)


# For the modules that make regular expressions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllSubmatches)  #237 (line in Coconut source)


def _operators(make: _coconut.typing.Callable[[T.Any], RegexLike]) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any, T.Any], MatchResult], _coconut.typing.Callable[[T.Any, T.Any], T.Any]]):  #250 (line in Coconut source)
    """(=~) and (=~~), given what makes a regular expression from a string."""  #251 (line in Coconut source)
    made = memoize(256)(make)  #252 (line in Coconut source)
    regex_of = lambda regex: made(regex) if (isinstance)(regex, (str, bytes)) else regex  #253 (line in Coconut source)
    return lambda source, regex: MatchResult(regex_of(regex), source), lambda source, regex: matchM(regex_of(regex), source)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operators)  #250 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "MatchOffset",  #258 (line in Coconut source)
    "MatchLength",  #259 (line in Coconut source)
    "MatchArray",  #260 (line in Coconut source)
    "MatchText",  #261 (line in Coconut source)
    "RegexLike",  #262 (line in Coconut source)
    "matchAll",  #263 (line in Coconut source)
    "matchOnce",  #264 (line in Coconut source)
    "matchCount",  #265 (line in Coconut source)
    "matchTest",  #266 (line in Coconut source)
    "matchAllText",  #267 (line in Coconut source)
    "matchOnceText",  #268 (line in Coconut source)
    "before",  #269 (line in Coconut source)
    "after",  #270 (line in Coconut source)
    "extract",  #271 (line in Coconut source)
    "MatchResult",  #272 (line in Coconut source)
    "match",  #273 (line in Coconut source)
    "matchM",  #274 (line in Coconut source)
    "getAllTextMatches",  #275 (line in Coconut source)
    "getAllMatches",  #276 (line in Coconut source)
    "getAllTextSubmatches",  #277 (line in Coconut source)
    "getAllSubmatches"]  #278 (line in Coconut source)
