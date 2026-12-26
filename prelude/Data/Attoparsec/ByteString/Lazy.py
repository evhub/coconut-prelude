#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x27cbfa05

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Attoparsec/ByteString/Lazy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.ByteString.Lazy (the attoparsec package): the parsers of
Data.Attoparsec.ByteString, for input that's an iterable of pieces, which are only taken
from it when they're needed.

    parseOnly(sepBy(takeWhile1((.!=44)), word8(44)), [b"1,2", b"3,4"]) == Right([b"1", b"23", b"4"])

As the whole input is there, a result is never a Partial. The rest of the input
in it is an iterable of pieces too. (A bytes counts as input that's in one piece.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Data.Attoparsec.ByteString import IResult  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Fail  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Partial  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Done  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import compareResults  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import eitherResult  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import lazy  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import match_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import maybeResult  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import parseWith  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import string  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import take  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Parser  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import atEnd  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import endOfInput  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import feed  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import try_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import choice  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import option  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import many_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import many1  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import many1_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import count  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import manyTill  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import manyTill_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import sepBy  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import sepBy_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import sepBy1  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import sepBy1_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import skipMany  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import skipMany1  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import eitherP  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Result  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import satisfy  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import satisfyWith  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import skip  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import word8  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import notWord8  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import anyWord8  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import peekWord8  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import peekWord8_  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import inClass  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import notInClass  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeWhile  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeWhile1  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeWhileIncluding  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeTill  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import skipWhile  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import scan  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import runScanner  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeByteString  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import takeLazyByteString  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import getChunk  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import _coconut_op_U3c_U3f_U3e  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.base.io import IO  #70 (line in Coconut source)
from prelude.base.io import print  #70 (line in Coconut source)
from prelude.base.types import Either  #71 (line in Coconut source)
from prelude.base.types import Unit  #71 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _parse_pieces  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def parse(p: Parser[T.Any], s: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> IResult:  #75 (line in Coconut source)
    """
    parse :: Parser a -> LazyByteString -> Result a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_parse_pieces)(b"", p, s)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #75 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def parseOnly(p: Parser[_coconut_typevar_A_0], s: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> Either[str, _coconut_typevar_A_0]:  #82 (line in Coconut source)
    """
    parseOnly :: Parser a -> LazyByteString -> Either String a
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(eitherResult)(parse(p, s))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseOnly)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def parseTest(p: Parser[T.Any], s: _coconut.typing.Union[bytes, _coconut.typing.Iterable[bytes]]) -> IO[Unit]:  #89 (line in Coconut source)
    """
    parseTest :: Show a => Parser a -> LazyByteString -> IO ()
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(print)(parse(p, s))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTest)  #89 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "parse",  #97 (line in Coconut source)
    "parseOnly",  #98 (line in Coconut source)
    "parseTest",  #99 (line in Coconut source)
    "IResult",  #100 (line in Coconut source)
    "Fail",  #101 (line in Coconut source)
    "Partial",  #102 (line in Coconut source)
    "Done",  #103 (line in Coconut source)
    "compareResults",  #104 (line in Coconut source)
    "eitherResult",  #105 (line in Coconut source)
    "match_",  #106 (line in Coconut source)
    "lazy",  #107 (line in Coconut source)
    "maybeResult",  #108 (line in Coconut source)
    "parseWith",  #109 (line in Coconut source)
    "string",  #110 (line in Coconut source)
    "take",  #111 (line in Coconut source)
    "Parser",  #112 (line in Coconut source)
    "atEnd",  #113 (line in Coconut source)
    "endOfInput",  #114 (line in Coconut source)
    "feed",  #115 (line in Coconut source)
    "try_",  #116 (line in Coconut source)
    "choice",  #117 (line in Coconut source)
    "option",  #118 (line in Coconut source)
    "many_",  #119 (line in Coconut source)
    "many1",  #120 (line in Coconut source)
    "many1_",  #121 (line in Coconut source)
    "count",  #122 (line in Coconut source)
    "manyTill",  #123 (line in Coconut source)
    "manyTill_",  #124 (line in Coconut source)
    "sepBy",  #125 (line in Coconut source)
    "sepBy_",  #126 (line in Coconut source)
    "sepBy1",  #127 (line in Coconut source)
    "sepBy1_",  #128 (line in Coconut source)
    "skipMany",  #129 (line in Coconut source)
    "skipMany1",  #130 (line in Coconut source)
    "eitherP",  #131 (line in Coconut source)
    "Result",  #132 (line in Coconut source)
    "satisfy",  #133 (line in Coconut source)
    "satisfyWith",  #134 (line in Coconut source)
    "skip",  #135 (line in Coconut source)
    "word8",  #136 (line in Coconut source)
    "notWord8",  #137 (line in Coconut source)
    "anyWord8",  #138 (line in Coconut source)
    "peekWord8",  #139 (line in Coconut source)
    "peekWord8_",  #140 (line in Coconut source)
    "inClass",  #141 (line in Coconut source)
    "notInClass",  #142 (line in Coconut source)
    "takeWhile",  #143 (line in Coconut source)
    "takeWhile1",  #144 (line in Coconut source)
    "takeWhileIncluding",  #145 (line in Coconut source)
    "takeTill",  #146 (line in Coconut source)
    "skipWhile",  #147 (line in Coconut source)
    "scan",  #148 (line in Coconut source)
    "runScanner",  #149 (line in Coconut source)
    "takeByteString",  #150 (line in Coconut source)
    "takeLazyByteString",  #151 (line in Coconut source)
    "getChunk", "_coconut_op_U3c_U3f_U3e"]  #152 (line in Coconut source)
