#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8d02034

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/SBV/Char.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Char: symbolic characters. Functions whose name ends in L1 know about Latin-1's characters,
and leave others alone.

The type of a character is here too, for `free(Char, "c")` and the like, since
prelude.Data.SBV.Char is this module.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import prelude.Data.Char as _Char  #9 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literal  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Char  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KChar  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Model import ite  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sOr  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SChar  #13 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SInteger  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def _char(c: str) -> SChar:  #16 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(KChar(), c)  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char)  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def elem(c: SChar, s: str) -> SBool:  #19 (line in Coconut source)
    """
    elem :: SChar -> SString -> SBool
    -- whether a character is one of some that are known
    """  #23 (line in Coconut source)
    return _coconut_tail_call_of(sOr)([c == _char(x) for x in s])  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #19 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def notElem(c: SChar, s: str) -> SBool:  #27 (line in Coconut source)
    """
    notElem :: SChar -> SString -> SBool
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(sNot)(elem(c, s))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #27 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def ord(c: SChar) -> SInteger:  #34 (line in Coconut source)
    """
    ord :: SChar -> SInteger
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(make)("convert", None, (c,), KUnbounded())  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ord)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def chr(n: SInteger) -> SChar:  #41 (line in Coconut source)
    """
    chr :: SInteger -> SChar
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(make)("convert", None, (n,), KChar())  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chr)  #41 (line in Coconut source)


_LATIN: str = bytes(range(256)).decode("latin-1")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


def _runs(pred: _coconut.typing.Callable[[str], bool]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]:  #51 (line in Coconut source)
    """The ranges of Latin-1's characters for which something holds."""  #52 (line in Coconut source)
    _coconut_where_inside_0 = [False, *map(pred, _LATIN), False]  #54 (line in Coconut source)
    _coconut_where_changes_0 = [i for i in range(257) if _coconut_where_inside_0[i] != _coconut_where_inside_0[i + 1]]  #55 (line in Coconut source)
    _coconut_where_starts_0 = _coconut_where_changes_0[::2]  #56 (line in Coconut source)
    _coconut_where_ends_0 = [i - 1 for i in _coconut_where_changes_0[1::2]]  #57 (line in Coconut source)


    return [(first, last) for first, last in zip(_coconut_where_starts_0, _coconut_where_ends_0)]  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #51 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _one_of(pred: _coconut.typing.Callable[[str], bool], c: SChar) -> SBool:  #60 (line in Coconut source)
    return _coconut_tail_call_of(sOr)([(_char(_LATIN[a]) <= c) & (c <= _char(_LATIN[b])) for a, b in _runs(pred)])  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #60 (line in Coconut source)


def _changed(func: _coconut.typing.Callable[[str], str], c: SChar) -> SChar:  #64 (line in Coconut source)
    return reduce(  #65 (line in Coconut source)
        lambda rest, x: ite(c == _char(x), _char(func(x)), rest),  #66 (line in Coconut source)
        [x for x in _LATIN if func(x) != x],  #67 (line in Coconut source)
        c)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def toLowerL1(c: SChar) -> SChar:  #72 (line in Coconut source)
    """
    toLowerL1 :: SChar -> SChar
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(_Char.toLower, c)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLowerL1)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def toUpperL1(c: SChar) -> SChar:  #79 (line in Coconut source)
    """
    toUpperL1 :: SChar -> SChar
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(_Char.toUpper, c)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUpperL1)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def digitToInt(c: SChar) -> SInteger:  #86 (line in Coconut source)
    """
    digitToInt :: SChar -> SInteger
    -- what a hexadecimal digit stands for, or -1
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(ite)(  #91 (line in Coconut source)
        isDigit(c), ord(c) - 48,  #92 (line in Coconut source)
        ite(  #93 (line in Coconut source)
            _one_of(lambda x: x in "abcdef", c), ord(c) - 87,  #94 (line in Coconut source)
            ite(_one_of(lambda x: x in "ABCDEF", c), ord(c) - 55, literal(-1))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digitToInt)  #86 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def intToDigit(n: SInteger) -> SChar:  #100 (line in Coconut source)
    """
    intToDigit :: SInteger -> SChar
    -- the digit for a number up to 15, or a space
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(ite)(  #105 (line in Coconut source)
        (n >= 0) & (n <= 9), chr(n + 48),  #106 (line in Coconut source)
        ite((n >= 10) & (n <= 15), chr(n + 87), _char(" ")))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intToDigit)  #100 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def isControlL1(c: SChar) -> SBool:  #111 (line in Coconut source)
    """
    isControlL1 :: SChar -> SBool
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isControl, c)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isControlL1)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def isSpaceL1(c: SChar) -> SBool:  #118 (line in Coconut source)
    """
    isSpaceL1 :: SChar -> SBool
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isSpace, c)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpaceL1)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def isLowerL1(c: SChar) -> SBool:  #125 (line in Coconut source)
    """
    isLowerL1 :: SChar -> SBool
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isLower, c)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLowerL1)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def isUpperL1(c: SChar) -> SBool:  #132 (line in Coconut source)
    """
    isUpperL1 :: SChar -> SBool
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isUpper, c)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isUpperL1)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def isAlphaL1(c: SChar) -> SBool:  #139 (line in Coconut source)
    """
    isAlphaL1 :: SChar -> SBool
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isAlpha, c)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAlphaL1)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def isAlphaNumL1(c: SChar) -> SBool:  #146 (line in Coconut source)
    """
    isAlphaNumL1 :: SChar -> SBool
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isAlphaNum, c)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAlphaNumL1)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def isPrintL1(c: SChar) -> SBool:  #153 (line in Coconut source)
    """
    isPrintL1 :: SChar -> SBool
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isPrint, c)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrintL1)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def isLetterL1(c: SChar) -> SBool:  #160 (line in Coconut source)
    """
    isLetterL1 :: SChar -> SBool
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isLetter, c)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLetterL1)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def isMarkL1(c: SChar) -> SBool:  #167 (line in Coconut source)
    """
    isMarkL1 :: SChar -> SBool
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isMark, c)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMarkL1)  #167 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def isNumberL1(c: SChar) -> SBool:  #174 (line in Coconut source)
    """
    isNumberL1 :: SChar -> SBool
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isNumber, c)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNumberL1)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def isPunctuationL1(c: SChar) -> SBool:  #181 (line in Coconut source)
    """
    isPunctuationL1 :: SChar -> SBool
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isPunctuation, c)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPunctuationL1)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def isSymbolL1(c: SChar) -> SBool:  #188 (line in Coconut source)
    """
    isSymbolL1 :: SChar -> SBool
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isSymbol, c)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymbolL1)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def isSeparatorL1(c: SChar) -> SBool:  #195 (line in Coconut source)
    """
    isSeparatorL1 :: SChar -> SBool
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isSeparator, c)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSeparatorL1)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def isDigit(c: SChar) -> SBool:  #202 (line in Coconut source)
    """
    isDigit :: SChar -> SBool
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isDigit, c)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDigit)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def isOctDigit(c: SChar) -> SBool:  #209 (line in Coconut source)
    """
    isOctDigit :: SChar -> SBool
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isOctDigit, c)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOctDigit)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def isHexDigit(c: SChar) -> SBool:  #216 (line in Coconut source)
    """
    isHexDigit :: SChar -> SBool
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isHexDigit, c)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isHexDigit)  #216 (line in Coconut source)


def isAscii(c: SChar) -> SBool:  #223 (line in Coconut source)
    """
    isAscii :: SChar -> SBool
    """  #226 (line in Coconut source)
    return c < _char("\x80")  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAscii)  #223 (line in Coconut source)


def isLatin1(c: SChar) -> SBool:  #230 (line in Coconut source)
    """
    isLatin1 :: SChar -> SBool
    """  #233 (line in Coconut source)
    return c <= _char("\xff")  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLatin1)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def isAsciiUpper(c: SChar) -> SBool:  #237 (line in Coconut source)
    """
    isAsciiUpper :: SChar -> SBool
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isAsciiUpper, c)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAsciiUpper)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def isAsciiLower(c: SChar) -> SBool:  #244 (line in Coconut source)
    """
    isAsciiLower :: SChar -> SBool
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_one_of)(_Char.isAsciiLower, c)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAsciiLower)  #244 (line in Coconut source)


__all__ = [  #251 (line in Coconut source)
    "Char",  #252 (line in Coconut source)
    "chr",  #253 (line in Coconut source)
    "digitToInt",  #254 (line in Coconut source)
    "elem",  #255 (line in Coconut source)
    "intToDigit",  #256 (line in Coconut source)
    "isAlphaL1",  #257 (line in Coconut source)
    "isAlphaNumL1",  #258 (line in Coconut source)
    "isAscii",  #259 (line in Coconut source)
    "isAsciiLower",  #260 (line in Coconut source)
    "isAsciiUpper",  #261 (line in Coconut source)
    "isControlL1",  #262 (line in Coconut source)
    "isDigit",  #263 (line in Coconut source)
    "isHexDigit",  #264 (line in Coconut source)
    "isLatin1",  #265 (line in Coconut source)
    "isLetterL1",  #266 (line in Coconut source)
    "isLowerL1",  #267 (line in Coconut source)
    "isMarkL1",  #268 (line in Coconut source)
    "isNumberL1",  #269 (line in Coconut source)
    "isOctDigit",  #270 (line in Coconut source)
    "isPrintL1",  #271 (line in Coconut source)
    "isPunctuationL1",  #272 (line in Coconut source)
    "isSeparatorL1",  #273 (line in Coconut source)
    "isSpaceL1",  #274 (line in Coconut source)
    "isSymbolL1",  #275 (line in Coconut source)
    "isUpperL1",  #276 (line in Coconut source)
    "notElem",  #277 (line in Coconut source)
    "ord",  #278 (line in Coconut source)
    "toLowerL1",  #279 (line in Coconut source)
    "toUpperL1"]  #280 (line in Coconut source)
