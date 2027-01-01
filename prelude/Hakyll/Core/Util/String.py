#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x36e36782

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Util/String.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Util.String (the hakyll package): functions of strs, with POSIX
regular expressions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.Text.Regex.Base import matchOnce  #9 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegex  #10 (line in Coconut source)
from prelude.Text.Regex.TDFA import Regex  #10 (line in Coconut source)


@memoize(256)  #13 (line in Coconut source)
@_coconut_tco  #14 (line in Coconut source)
@_coconut_lazy_annotated  #14 (line in Coconut source)
def _regex(pattern: str) -> Regex:  #14 (line in Coconut source)
    return _coconut_tail_call_of(makeRegex)(pattern)  #14 (line in Coconut source)



def _found(pattern: str, source: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, str, str])]:  #17 (line in Coconut source)
    """What's before, in, and after the first match, unless there's nothing in it."""  #18 (line in Coconut source)
    result = matchOnce(_regex(pattern), source)  #19 (line in Coconut source)
    if not ((isinstance)(result, Just)):  #20 (line in Coconut source)
        return None  #21 (line in Coconut source)
    start, size = result.x.arrElems[0]  #22 (line in Coconut source)
    if not size:  #23 (line in Coconut source)
        return None  #24 (line in Coconut source)
    return source[:start], source[start:start + size], source[start + size:]  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #17 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def trim(text: str) -> str:  #28 (line in Coconut source)
    """
    trim :: String -> String
    -- without the spaces around it
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(text.strip)()  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trim)  #28 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _replaced(  #36 (line in Coconut source)
    pattern: str,  #37 (line in Coconut source)
    func: _coconut.typing.Callable[[str], str],  #38 (line in Coconut source)
    source: str,  #39 (line in Coconut source)
    done: T.Tuple[str, ...]  #40 (line in Coconut source)
    ) -> str:  #41 (line in Coconut source)
    while True:  #36 (line in Coconut source)
        _coconut_case_match_to_0 = _found(pattern, source)  #42 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #43 (line in Coconut source)
            _coconut_match_set_name_before = _coconut.unmatched  #43 (line in Coconut source)
            _coconut_match_set_name_matched = _coconut.unmatched  #43 (line in Coconut source)
            _coconut_match_set_name_after = _coconut.unmatched  #43 (line in Coconut source)
            before = _coconut.unmatched  #43 (line in Coconut source)
            matched = _coconut.unmatched  #43 (line in Coconut source)
            after = _coconut.unmatched  #43 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3):  #43 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_case_match_to_0[0]  #43 (line in Coconut source)
            _coconut_match_set_name_matched = _coconut_case_match_to_0[1]  #43 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_case_match_to_0[2]  #43 (line in Coconut source)
            _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            before = _coconut_match_set_name_before  #43 (line in Coconut source)
            matched = _coconut_match_set_name_matched  #43 (line in Coconut source)
            after = _coconut_match_set_name_after  #43 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #43 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (before, matched, after)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            try:  #44 (line in Coconut source)
                _coconut_tre_check_0 = _replaced is _coconut_recursive_func_0  #44 (line in Coconut source)
            except _coconut.NameError:  #44 (line in Coconut source)
                _coconut_tre_check_0 = False  #44 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #44 (line in Coconut source)
                (pattern, func, source, done,) = (pattern, func, after, (*done, before, func(matched)),)  #44 (line in Coconut source)
                continue  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                return _coconut_tail_call_of(_replaced)(pattern, func, after, (*done, before, func(matched)))  #44 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            return "".join((*done, source))  #46 (line in Coconut source)
        return None  #36 (line in Coconut source)

_coconut_recursive_func_0 = _replaced  #36 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #36 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def replaceAll(pattern: str, func: _coconut.typing.Callable[[str], str], source: str) -> str:  #49 (line in Coconut source)
    """
    replaceAll :: String -> (String -> String) -> String -> String
    -- every match of a regular expression replaced by what a function makes of it
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(_replaced)(pattern, func, source, ())  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceAll)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _pieces(pattern: str, source: str, done: T.Tuple[str, ...]) -> T.Tuple[str, ...]:  #57 (line in Coconut source)
    while True:  #57 (line in Coconut source)
        _coconut_case_match_to_1 = _found(pattern, source)  #58 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #59 (line in Coconut source)
            _coconut_match_set_name_before = _coconut.unmatched  #59 (line in Coconut source)
            _coconut_match_set_name_after = _coconut.unmatched  #59 (line in Coconut source)
            before = _coconut.unmatched  #59 (line in Coconut source)
            after = _coconut.unmatched  #59 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #59 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_case_match_to_1[0]  #59 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_case_match_to_1[2]  #59 (line in Coconut source)
            _coconut_case_match_check_1 = True  #59 (line in Coconut source)
        if _coconut_case_match_check_1:  #59 (line in Coconut source)
            before = _coconut_match_set_name_before  #59 (line in Coconut source)
            after = _coconut_match_set_name_after  #59 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #59 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (before, _, after)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #59 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #59 (line in Coconut source)
            try:  #60 (line in Coconut source)
                _coconut_tre_check_0 = _pieces is _coconut_recursive_func_1  #60 (line in Coconut source)
            except _coconut.NameError:  #60 (line in Coconut source)
                _coconut_tre_check_0 = False  #60 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #60 (line in Coconut source)
                (pattern, source, done,) = (pattern, after, (*done, before),)  #60 (line in Coconut source)
                continue  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                return _coconut_tail_call_of(_pieces)(pattern, after, (*done, before))  #60 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #61 (line in Coconut source)
            return (*done, source)  #62 (line in Coconut source)
        return None  #57 (line in Coconut source)

_coconut_recursive_func_1 = _pieces  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #57 (line in Coconut source)


def splitAll(pattern: str, source: str) -> T.List[str]:  #65 (line in Coconut source)
    """
    splitAll :: String -> String -> [String]
    -- what's between the matches of a regular expression, without what's empty
    """  #69 (line in Coconut source)
    return [piece for piece in _pieces(pattern, source, ()) if piece]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAll)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def needlePrefix(needle: str, haystack: str) -> Maybe[str]:  #73 (line in Coconut source)
    """
    needlePrefix :: String -> String -> Maybe String
    -- what's before the first of the needles in the haystack
    """  #77 (line in Coconut source)
    if haystack and needle in haystack:  #78 (line in Coconut source)
        return _coconut_tail_call_of(Just)(haystack.partition(needle)[0])  #78 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needlePrefix)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def removeWinPathSeparator(path: str) -> str:  #81 (line in Coconut source)
    """
    removeWinPathSeparator :: String -> String
    -- with /s for the \\s
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(path.replace)("\\", "/")  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeWinPathSeparator)  #81 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "trim",  #90 (line in Coconut source)
    "replaceAll",  #91 (line in Coconut source)
    "splitAll",  #92 (line in Coconut source)
    "needlePrefix",  #93 (line in Coconut source)
    "removeWinPathSeparator"]  #94 (line in Coconut source)
