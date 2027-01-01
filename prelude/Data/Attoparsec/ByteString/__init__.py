#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c7c9a78

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Attoparsec/ByteString/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Attoparsec.ByteString (the attoparsec package): fast parsers of bytes that
might arrive in pieces.

    from prelude.Data.Attoparsec.ByteString import *

    @do
    async def packet() -> Parser[(int; bytes)]:
        kind = await anyWord8
        size = await anyWord8
        return take(size).__fmap__(payload => (kind, payload))

    parseOnly(packet(), b"\\x01\\x03abc") == Right((1, b"abc"))

These work with Word8s, which are ints; Data.Attoparsec.ByteString.Char8 has
the same parsers for bytes that hold text. Data.Attoparsec.Text explains how to
parse input a piece at a time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Attoparsec.Combinator")  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import *  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import _coconut_op_U3c_U3f_U3e  #24 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Parser  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import IResult  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Fail  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Partial  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import Done  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import compareResults  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import eitherResult  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import match_  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import maybeResult  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parse  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseOnly  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseTest  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import parseWith  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import string  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _class_members  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _element  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _including  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _peek  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _peek_now  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _chunk  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _reader  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _rest  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _scanner  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _take_while  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import _take_while1  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Internal import take  #25 (line in Coconut source)

Result = IResult  #54 (line in Coconut source)


# Word8s:


@_coconut_tco  #60 (line in Coconut source)
def satisfy(pred: _coconut.typing.Callable[[int], bool]) -> Parser[int]:  #60 (line in Coconut source)
    """
    satisfy :: (Word8 -> Bool) -> Parser Word8
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_element)(pred, "satisfy")  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #60 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def satisfyWith(func: _coconut.typing.Callable[[int], _coconut_typevar_A_0], pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool]) -> Parser[_coconut_typevar_A_0]:  #67 (line in Coconut source)
    """
    satisfyWith :: (Word8 -> a) -> (a -> Bool) -> Parser a
    -- the next byte, converted with func, if pred holds for that
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(_element)(pred, "satisfyWith", func)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfyWith)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def skip(pred: _coconut.typing.Callable[[int], bool]) -> Parser[Unit]:  #75 (line in Coconut source)
    """
    skip :: (Word8 -> Bool) -> Parser ()
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_element(pred, "skip").__fmap__)(const(()))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def word8(w: int) -> Parser[int]:  #82 (line in Coconut source)
    """
    word8 :: Word8 -> Parser Word8
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy((_coconut_complex_partial(_coconut.operator.eq, {1: w}, 2, ()))), str(w))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(word8)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def notWord8(w: int) -> Parser[int]:  #89 (line in Coconut source)
    """
    notWord8 :: Word8 -> Parser Word8
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3f_U3e))(satisfy((_coconut_complex_partial(_coconut.operator.ne, {1: w}, 2, ()))), f"not {w}")  #93 (line in Coconut source)


#: anyWord8 :: Parser Word8
if not TYPE_CHECKING: _coconut_lazy_annotate_def(notWord8)  #89 (line in Coconut source)


anyWord8: Parser[int] = satisfy(const(True))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

#: peekWord8 :: Parser (Maybe Word8)
#: -- the next byte, or Nothing at the end, without reading it
peekWord8: Parser[Maybe[int]] = _reader(_coconut_partial(_peek, ident))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: peekWord8' :: Parser Word8
#: -- the next byte, without reading it; fails at the end
peekWord8_: Parser[int] = _reader(_coconut_partial(_peek_now, ident))  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _class_bytes(spec: str) -> T.FrozenSet[int]:  #108 (line in Coconut source)
    return _coconut_tail_call_of((frozenset))(  #112 (line in Coconut source)
        (map)(ord,  #111 (line in Coconut source)
        (_class_members)(spec)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_bytes)  #108 (line in Coconut source)


def inClass(spec: str) -> _coconut.typing.Callable[[int], bool]:  #116 (line in Coconut source)
    """
    inClass :: String -> Word8 -> Bool
    -- whether a byte is one of those in spec, which can have ranges:
    --  inClass("a-zA-Z_"). (To include a -, put it first or last.)
    """  #121 (line in Coconut source)
    members = _class_bytes(spec)  #122 (line in Coconut source)
    return lambda w: w in members  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inClass)  #116 (line in Coconut source)


def notInClass(spec: str) -> _coconut.typing.Callable[[int], bool]:  #126 (line in Coconut source)
    """
    notInClass :: String -> Word8 -> Bool
    """  #129 (line in Coconut source)
    members = _class_bytes(spec)  #130 (line in Coconut source)
    return lambda w: w not in members  #131 (line in Coconut source)


# ByteStrings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notInClass)  #126 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[int], bool]) -> Parser[bytes]:  #137 (line in Coconut source)
    """
    takeWhile :: (Word8 -> Bool) -> Parser ByteString
    -- the longest run of bytes that pred holds for, which can be empty (so
    --  many(takeWhile(...)) never ends)
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_take_while)(pred)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #137 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def takeWhile1(pred: _coconut.typing.Callable[[int], bool]) -> Parser[bytes]:  #146 (line in Coconut source)
    """
    takeWhile1 :: (Word8 -> Bool) -> Parser ByteString
    -- takeWhile, but fails if there isn't at least one
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_take_while1)(pred)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile1)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def takeWhileIncluding(pred: _coconut.typing.Callable[[int], bool]) -> Parser[bytes]:  #154 (line in Coconut source)
    """
    takeWhileIncluding :: (Word8 -> Bool) -> Parser ByteString
    -- takeWhile, and the byte that ended it; fails if the input ends first
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(_reader)(_coconut_partial(_including, pred, 0))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileIncluding)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def takeTill(pred: _coconut.typing.Callable[[int], bool]) -> Parser[bytes]:  #162 (line in Coconut source)
    """
    takeTill :: (Word8 -> Bool) -> Parser ByteString
    -- everything before the first byte that pred holds for
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_take_while)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTill)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def skipWhile(pred: _coconut.typing.Callable[[int], bool]) -> Parser[Unit]:  #170 (line in Coconut source)
    """
    skipWhile :: (Word8 -> Bool) -> Parser ()
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_take_while(pred).__fmap__)(const(()))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipWhile)  #170 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #177 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def scan(state: _coconut_typevar_S_0, func: _coconut.typing.Callable[[_coconut_typevar_S_0, int], Maybe[_coconut_typevar_S_0]]) -> Parser[bytes]:  #177 (line in Coconut source)
    """
    scan :: s -> (s -> Word8 -> Maybe s) -> Parser ByteString
    -- bytes for as long as func gives a new state for them
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_scanner(state, func).__fmap__)(_coconut.operator.itemgetter((0)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #177 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def runScanner(state: _coconut_typevar_S_1, func: _coconut.typing.Callable[[_coconut_typevar_S_1, int], Maybe[_coconut_typevar_S_1]]) -> Parser[(_coconut.typing.Tuple[bytes, _coconut_typevar_S_1])]:  #185 (line in Coconut source)
    """
    runScanner :: s -> (s -> Word8 -> Maybe s) -> Parser (ByteString, s)
    -- scan, with the last state
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_scanner)(state, func)  #190 (line in Coconut source)


#: takeByteString :: Parser ByteString
#: -- all of the rest of the input
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScanner)  #185 (line in Coconut source)


takeByteString: Parser[bytes] = _reader(_rest)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
takeLazyByteString = takeByteString  #196 (line in Coconut source)

#: getChunk :: Parser (Maybe ByteString)
#: -- what's left of the pieces of input that have arrived, without reading it,
#: --  or Nothing at the end
getChunk: Parser[Maybe[bytes]] = _reader(_chunk)  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U3f_U3e",  #204 (line in Coconut source)
    "IResult",  #206 (line in Coconut source)
    "Fail",  #207 (line in Coconut source)
    "Partial",  #208 (line in Coconut source)
    "Done",  #209 (line in Coconut source)
    "compareResults",  #210 (line in Coconut source)
    "eitherResult",  #211 (line in Coconut source)
    "match_",  #212 (line in Coconut source)
    "lazy",  #213 (line in Coconut source)
    "maybeResult",  #214 (line in Coconut source)
    "parse",  #215 (line in Coconut source)
    "parseOnly",  #216 (line in Coconut source)
    "parseTest",  #217 (line in Coconut source)
    "parseWith",  #218 (line in Coconut source)
    "string",  #219 (line in Coconut source)
    "take",  #220 (line in Coconut source)
    "Parser",  #221 (line in Coconut source)
    "atEnd",  #222 (line in Coconut source)
    "endOfInput",  #223 (line in Coconut source)
    "feed",  #224 (line in Coconut source)
    "try_",  #225 (line in Coconut source)
    "choice",  #226 (line in Coconut source)
    "option",  #227 (line in Coconut source)
    "many_",  #228 (line in Coconut source)
    "many1",  #229 (line in Coconut source)
    "many1_",  #230 (line in Coconut source)
    "count",  #231 (line in Coconut source)
    "manyTill",  #232 (line in Coconut source)
    "manyTill_",  #233 (line in Coconut source)
    "sepBy",  #234 (line in Coconut source)
    "sepBy_",  #235 (line in Coconut source)
    "sepBy1",  #236 (line in Coconut source)
    "sepBy1_",  #237 (line in Coconut source)
    "skipMany",  #238 (line in Coconut source)
    "skipMany1",  #239 (line in Coconut source)
    "eitherP",  #240 (line in Coconut source)
    "Result",  #241 (line in Coconut source)
    "satisfy",  #242 (line in Coconut source)
    "satisfyWith",  #243 (line in Coconut source)
    "skip",  #244 (line in Coconut source)
    "word8",  #245 (line in Coconut source)
    "notWord8",  #246 (line in Coconut source)
    "anyWord8",  #247 (line in Coconut source)
    "peekWord8",  #248 (line in Coconut source)
    "peekWord8_",  #249 (line in Coconut source)
    "inClass",  #250 (line in Coconut source)
    "notInClass",  #251 (line in Coconut source)
    "takeWhile",  #252 (line in Coconut source)
    "takeWhile1",  #253 (line in Coconut source)
    "takeWhileIncluding",  #254 (line in Coconut source)
    "takeTill",  #255 (line in Coconut source)
    "skipWhile",  #256 (line in Coconut source)
    "scan",  #257 (line in Coconut source)
    "runScanner",  #258 (line in Coconut source)
    "takeByteString",  #259 (line in Coconut source)
    "takeLazyByteString",  #260 (line in Coconut source)
    "getChunk"]  #261 (line in Coconut source)
