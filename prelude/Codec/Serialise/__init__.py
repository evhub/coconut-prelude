#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ac3fb5c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Codec/Serialise/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Serialise (the serialise package): values as bytes, in CBOR, a binary
format like JSON that other languages can read.

    data Point(x: int, y: float)

    serialise(Point(1, 2.5))            # b"\\x83\\x00\\x01\\xfb@\\x04\\x00\\x00\\x00\\x00\\x00\\x00"
    deserialise(Point, _)               # Point(1, 2.5)
    deserialiseOrFail(int, b"\\xf6")     # Left(DeserialiseFailure("expected an integer, but got null"))

The bytes are the same as in Haskell: a constructor is a list of its number and
its fields. To read something, give its type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.Codec.CBOR.Term import decodeTerm  #19 (line in Coconut source)
from prelude.Codec.Serialise.Class import DeserialiseFailure  #20 (line in Coconut source)
from prelude.Codec.Serialise.Class import Serialise  #20 (line in Coconut source)
from prelude.Codec.Serialise.Class import decode  #20 (line in Coconut source)
from prelude.Codec.Serialise.Class import encode  #20 (line in Coconut source)
from prelude.Control.Exception import throwIO  #21 (line in Coconut source)
from prelude.Data.ByteString import hPut  #22 (line in Coconut source)
from prelude.Data.ByteString import readFile  #22 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #22 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #23 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #23 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def serialise(x: T.Any) -> bytes:  #27 (line in Coconut source)
    """
    serialise :: Serialise a => a -> ByteString
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(encode)(x)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serialise)  #27 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def serialiseIncremental(x: T.Any) -> Builder:  #34 (line in Coconut source)
    """
    serialiseIncremental :: Serialise a => a -> Builder
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(byteString)(encode(x))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serialiseIncremental)  #34 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def deserialiseOrFail(tp: TypeForm[_coconut_typevar_A_0], bs: bytes) -> Either[DeserialiseFailure, _coconut_typevar_A_0]:  #41 (line in Coconut source)
    """
    deserialiseOrFail :: Serialise a => ByteString -> Either DeserialiseFailure a
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(either)(_coconut_base_compose(DeserialiseFailure, (Left, 0, False)), _coconut_partial(_made, tp), decodeTerm(bs))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deserialiseOrFail)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _made(tp: T.Any, term: T.Any) -> Either[DeserialiseFailure, T.Any]:  #48 (line in Coconut source)
    try:  #49 (line in Coconut source)
        return Right(decode(tp, term))  #50 (line in Coconut source)
    except DeserialiseFailure as failure:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Left)(failure)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #48 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)

def deserialise(tp: TypeForm[_coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #55 (line in Coconut source)
    """
    deserialise :: Serialise a => ByteString -> a
    -- raises a DeserialiseFailure if it isn't one
    """  #59 (line in Coconut source)
    _coconut_case_match_to_0 = deserialiseOrFail(tp, bs)  #60 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #61 (line in Coconut source)
        _coconut_match_set_name_failure = _coconut.unmatched  #61 (line in Coconut source)
        failure = _coconut.unmatched  #61 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #61 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #61 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut_match_temp_0[0]  #61 (line in Coconut source)
            _coconut_case_match_check_0 = True  #61 (line in Coconut source)
    if _coconut_case_match_check_0:  #61 (line in Coconut source)
        failure = _coconut_match_set_name_failure  #61 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
        raise failure  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #63 (line in Coconut source)
            x = _coconut.unmatched  #63 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #63 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                _coconut_case_match_check_0 = True  #63 (line in Coconut source)
        if _coconut_case_match_check_0:  #63 (line in Coconut source)
            x = _coconut_match_set_name_x  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
            return x  #64 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #60 (line in Coconut source)
                _coconut.match_already_handled()  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #60 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deserialise)  #55 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def hPutSerialise(handle: T.Any, x: T.Any) -> IO[Unit]:  #67 (line in Coconut source)
    """
    hPutSerialise :: Serialise a => Handle -> a -> IO ()
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(hPut)(handle, serialise(x))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutSerialise)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def writeFileSerialise(path: str, x: T.Any) -> IO[Unit]:  #74 (line in Coconut source)
    """
    writeFileSerialise :: Serialise a => FilePath -> a -> IO ()
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, serialise(x))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileSerialise)  #74 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def readFileDeserialise(tp: TypeForm[_coconut_typevar_A_2], path: str) -> IO[_coconut_typevar_A_2]:  #81 (line in Coconut source)
    """
    readFileDeserialise :: Serialise a => FilePath -> IO a
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__bind__)(  #85 (line in Coconut source)
        lambda bs: either(throwIO, IO.__pure__, deserialiseOrFail(tp, bs)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileDeserialise)  #81 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "serialise",  #91 (line in Coconut source)
    "deserialise",  #92 (line in Coconut source)
    "deserialiseOrFail",  #93 (line in Coconut source)
    "DeserialiseFailure",  #94 (line in Coconut source)
    "serialiseIncremental",  #95 (line in Coconut source)
    "Serialise",  #96 (line in Coconut source)
    "encode",  #97 (line in Coconut source)
    "decode",  #98 (line in Coconut source)
    "writeFileSerialise",  #99 (line in Coconut source)
    "readFileDeserialise",  #100 (line in Coconut source)
    "hPutSerialise"]  #101 (line in Coconut source)
