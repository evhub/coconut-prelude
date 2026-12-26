#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1cde18de

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Text/Regex/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Regex (the regex-compat package): matching, replacing, and splitting with
POSIX regular expressions.

    subRegex(mkRegex("([a-z]+)=([0-9]+)"), "a=1, b=2", "\\\\2:\\\\1") == "1:a, 2:b"
    splitRegex(mkRegex(" *, *"), "one, two ,three") == ["one", "two", "three"]

Text.Regex.TDFA describes the regular expressions, and has the (=~) operator.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Array import elems  #12 (line in Coconut source)
from prelude.Text.Regex.Base import MatchResult  #13 (line in Coconut source)
from prelude.Text.Regex.Base import getAllMatches  #13 (line in Coconut source)
from prelude.Text.Regex.Base import matchAllText  #13 (line in Coconut source)
from prelude.Text.Regex.TDFA import CompOption  #14 (line in Coconut source)
from prelude.Text.Regex.TDFA import Regex  #14 (line in Coconut source)
from prelude.Text.Regex.TDFA import defaultExecOpt  #14 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegex  #14 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegexOpts  #14 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def mkRegex(source: str) -> Regex:  #23 (line in Coconut source)
    """
    mkRegex :: String -> Regex
    -- ^ and $ match at each line, and case matters
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(makeRegex)(source)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRegex)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def mkRegexWithOpts(source: str, single_line: bool, case_sensitive: bool) -> Regex:  #31 (line in Coconut source)
    """
    mkRegexWithOpts :: String -> Bool -> Bool -> Regex
    -- whether ^ and $ match at each line, and . doesn't match a newline; and
    --  whether case matters
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(makeRegexOpts)(CompOption(case_sensitive, single_line), defaultExecOpt, source)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRegexWithOpts)  #31 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def matchRegex(regex: Regex, s: str) -> Maybe[_coconut.typing.Sequence[str]]:  #40 (line in Coconut source)
    """
    matchRegex :: Regex -> String -> Maybe [String]
    -- the groups of the first match
    """  #44 (line in Coconut source)
    _coconut_where_found_0 = MatchResult(regex, s)  #46 (line in Coconut source)


    if _coconut_where_found_0:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0.mrSubList)  #45 (line in Coconut source)
    return nothing  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchRegex)  #40 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def matchRegexAll(regex: Regex, s: str) -> Maybe[(_coconut.typing.Tuple[str, str, str, _coconut.typing.Sequence[str]])]:  #49 (line in Coconut source)
    """
    matchRegexAll :: Regex -> String -> Maybe (String, String, String, [String])
    -- what's before the first match, the match, what's after it, and its groups
    """  #53 (line in Coconut source)
    _coconut_where_found_1 = MatchResult(regex, s)  #55 (line in Coconut source)


    if _coconut_where_found_1:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tuple(_coconut_where_found_1))  #54 (line in Coconut source)
    return nothing  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchRegexAll)  #49 (line in Coconut source)


def subRegex(regex: Regex, s: str, replacement: str) -> str:  #58 (line in Coconut source)
    """
    subRegex :: Regex -> String -> String -> String
    -- replaces every match. In the replacement, \\1 is the first group, \\2 the
    --  second, and so on, \\0 is the whole match, and \\\\ is a backslash
    """  #63 (line in Coconut source)
    _coconut_where_new_0 = [  #67 (line in Coconut source)
        _filled(replacement, [text for text, _ in elems(texts)])  #68 (line in Coconut source)
        for texts in matchAllText(regex, s)]  #69 (line in Coconut source)


    return (  #64 (line in Coconut source)
        "".join(flatten(zip_longest(_between(regex, s), _coconut_where_new_0, fillvalue=""))) if s else "")  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subRegex)  #58 (line in Coconut source)


_reference = makeRegex(r"\\(\\|[0-9]+)")  #73 (line in Coconut source)


def _filled(replacement: str, groups: _coconut.typing.Sequence[str]) -> str:  #76 (line in Coconut source)
    """The replacement, with the groups that it refers to."""  #77 (line in Coconut source)
    _coconut_where_new_1 = [  #81 (line in Coconut source)
        "\\" if ref == "\\" else groups[int(ref)] for ref in _references(replacement)]  #82 (line in Coconut source)


    return "".join(  #78 (line in Coconut source)
        flatten(zip_longest(_between(_reference, replacement), _coconut_where_new_1, fillvalue="")))  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #76 (line in Coconut source)


def _references(replacement: str) -> _coconut.typing.Iterable[str]:  #86 (line in Coconut source)
    return [elems(texts)[1][0] for texts in matchAllText(_reference, replacement)]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_references)  #86 (line in Coconut source)


def _between(regex: Regex, s: str) -> _coconut.typing.Sequence[str]:  #91 (line in Coconut source)
    """What's before, between, and after the matches."""  #92 (line in Coconut source)
    _coconut_where_places_0 = getAllMatches(MatchResult(regex, s))  #94 (line in Coconut source)
    _coconut_where_starts_0 = [start for start, _ in _coconut_where_places_0]  #95 (line in Coconut source)
    _coconut_where_ends_0 = [start + size for start, size in _coconut_where_places_0]  #96 (line in Coconut source)


    return [s[start:end] for start, end in zip([0, *_coconut_where_ends_0], [*_coconut_where_starts_0, None])]  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def splitRegex(regex: Regex, s: str) -> _coconut.typing.Sequence[str]:  #99 (line in Coconut source)
    """
    splitRegex :: Regex -> String -> [String]
    -- what's between the matches, which are the delimiters
    """  #103 (line in Coconut source)
    if s:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_between)(regex, s)  #104 (line in Coconut source)
    return []  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRegex)  #99 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "Regex",  #108 (line in Coconut source)
    "mkRegex",  #109 (line in Coconut source)
    "mkRegexWithOpts",  #110 (line in Coconut source)
    "matchRegex",  #111 (line in Coconut source)
    "matchRegexAll",  #112 (line in Coconut source)
    "subRegex",  #113 (line in Coconut source)
    "splitRegex"]  #114 (line in Coconut source)
