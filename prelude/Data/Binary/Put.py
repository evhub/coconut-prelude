#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x565c6e87

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Binary/Put.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Binary.Put: a monad for encoding binary data (the binary package),
which is a Writer of a ByteString Builder.

    @do
    async def packet(kind: int, payload: bytes) -> Put:
        await putWord8(kind)
        await putWord16be(len(payload))
        return putByteString(payload)

    runPut(packet(1, b"abc")) == b"\x01\x00\x03abc"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import charUtf8  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import doubleBE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import doubleLE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import floatBE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import floatLE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int16BE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int16LE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int32BE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int32LE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int64BE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int64LE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import int8  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import stringUtf8  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word16BE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word16LE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word32BE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word32LE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word64BE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word64LE  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import word8  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import doubleHost  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import floatHost  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import int16Host  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import int32Host  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import int64Host  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import word16Host  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import word32Host  #42 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import word64Host  #42 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields_PutM(_coconut.typing.Tuple['_coconut_typevar_A_0', 'Builder'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __match_args__ = ('result', 'builder')  #54 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_0', builder: 'Builder'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def builder(self) -> 'Builder':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields_PutM(_coconut.typing.NamedTuple("PutM", [("result", '_coconut_typevar_A_0'), ("builder", 'Builder')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class PutM(_coconut_data_fields_PutM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
    """
    newtype PutM a = Put {unPut :: PairS a}
    -- a result, and a Builder of what's been written; a Put (which is
    --  PutM[Unit]) is also a Monoid
    """  #59 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('result', 'builder')  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        result: _coconut_typevar_A_0  #54 (line in Coconut source)
        builder: Builder  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, builder,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __pure__(x: T.Any) -> PutM[T.Any]:  #61 (line in Coconut source)
        return PutM(x, _empty)  #61 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PutM[_coconut_typevar_B_0]:  #63 (line in Coconut source)
        return PutM(func(self.result), self.builder)  #63 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], PutM[_coconut_typevar_B_1]]) -> PutM[_coconut_typevar_B_1]:  #65 (line in Coconut source)
        _coconut_where_more_0 = asPutM(func(self.result))  #67 (line in Coconut source)

        return PutM(_coconut_where_more_0.result, self.builder.__mappend__(_coconut_where_more_0.builder))  #66 (line in Coconut source)


    def __mappend__(self, other: PutM[_coconut_typevar_B_2]) -> PutM[_coconut_typevar_B_2]:  #69 (line in Coconut source)
        return PutM(other.result, self.builder.__mappend__(other.builder))  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __mempty__() -> PutM[Unit]:  #73 (line in Coconut source)
        return PutM((), _empty)  #73 (line in Coconut source)


    def __repr__(self) -> str:  #75 (line in Coconut source)
        return f"<PutM {self.result!r} {self.builder!r}>"  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'builder'))  #75 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    Put = _coconut.TypeAliasType("Put", 'PutM[Unit]')  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    Put = _coconut_type_alias('Put', 'PutM[Unit]', _coconut.globals())  #78 (line in Coconut source)


_empty: Builder = byteString(b"")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def asPutM(m: T.Any) -> PutM[T.Any]:  #83 (line in Coconut source)
    """
    asPutM :: PutM a -> PutM a
    -- resolves placeholders like pure(x) to PutM
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, PutM.__pure__(()))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPutM)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def runPut(m: PutM[T.Any]) -> bytes:  #91 (line in Coconut source)
    """
    runPut :: Put -> ByteString
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(execPut(m).build)()  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPut)  #91 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #98 (line in Coconut source)

def runPutM(m: PutM[_coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, bytes]):  #98 (line in Coconut source)
    """
    runPutM :: PutM a -> (a, ByteString)
    """  #101 (line in Coconut source)
    return (asPutM(m).result, runPut(m))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPutM)  #98 (line in Coconut source)


def execPut(m: PutM[T.Any]) -> Builder:  #105 (line in Coconut source)
    """
    execPut :: PutM a -> Builder
    """  #108 (line in Coconut source)
    return asPutM(m).builder  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execPut)  #105 (line in Coconut source)


def putBuilder(builder: Builder) -> Put:  #112 (line in Coconut source)
    """
    putBuilder :: Builder -> Put
    """  #115 (line in Coconut source)
    return PutM((), builder)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putBuilder)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def putByteString(bs: bytes) -> Put:  #119 (line in Coconut source)
    """
    putByteString :: ByteString -> Put
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(byteString(bs))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putByteString)  #119 (line in Coconut source)


putLazyByteString = putByteString  #126 (line in Coconut source)
putShortByteString = putByteString  #127 (line in Coconut source)

#: flush :: Put
#: -- starts a new chunk in Haskell, and does nothing here
flush: Put = putBuilder(_empty)  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def putWord8(x: int) -> Put:  #134 (line in Coconut source)
    """
    putWord8 :: Word8 -> Put
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word8(x))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord8)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def putInt8(x: int) -> Put:  #141 (line in Coconut source)
    """
    putInt8 :: Int8 -> Put
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int8(x))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt8)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def putWord16be(x: int) -> Put:  #148 (line in Coconut source)
    """
    putWord16be :: Word16 -> Put
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word16BE(x))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord16be)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def putWord32be(x: int) -> Put:  #155 (line in Coconut source)
    """
    putWord32be :: Word32 -> Put
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word32BE(x))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord32be)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def putWord64be(x: int) -> Put:  #162 (line in Coconut source)
    """
    putWord64be :: Word64 -> Put
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64BE(x))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord64be)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def putInt16be(x: int) -> Put:  #169 (line in Coconut source)
    """
    putInt16be :: Int16 -> Put
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int16BE(x))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt16be)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def putInt32be(x: int) -> Put:  #176 (line in Coconut source)
    """
    putInt32be :: Int32 -> Put
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int32BE(x))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt32be)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def putInt64be(x: int) -> Put:  #183 (line in Coconut source)
    """
    putInt64be :: Int64 -> Put
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64BE(x))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt64be)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def putFloatbe(x: float) -> Put:  #190 (line in Coconut source)
    """
    putFloatbe :: Float -> Put
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(floatBE(x))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloatbe)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def putDoublebe(x: float) -> Put:  #197 (line in Coconut source)
    """
    putDoublebe :: Double -> Put
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(doubleBE(x))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoublebe)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def putWord16le(x: int) -> Put:  #204 (line in Coconut source)
    """
    putWord16le :: Word16 -> Put
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word16LE(x))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord16le)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def putWord32le(x: int) -> Put:  #211 (line in Coconut source)
    """
    putWord32le :: Word32 -> Put
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word32LE(x))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord32le)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def putWord64le(x: int) -> Put:  #218 (line in Coconut source)
    """
    putWord64le :: Word64 -> Put
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64LE(x))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord64le)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def putInt16le(x: int) -> Put:  #225 (line in Coconut source)
    """
    putInt16le :: Int16 -> Put
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int16LE(x))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt16le)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def putInt32le(x: int) -> Put:  #232 (line in Coconut source)
    """
    putInt32le :: Int32 -> Put
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int32LE(x))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt32le)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def putInt64le(x: int) -> Put:  #239 (line in Coconut source)
    """
    putInt64le :: Int64 -> Put
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64LE(x))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt64le)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def putFloatle(x: float) -> Put:  #246 (line in Coconut source)
    """
    putFloatle :: Float -> Put
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(floatLE(x))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloatle)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def putDoublele(x: float) -> Put:  #253 (line in Coconut source)
    """
    putDoublele :: Double -> Put
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(doubleLE(x))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoublele)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def putWord16host(x: int) -> Put:  #260 (line in Coconut source)
    """
    putWord16host :: Word16 -> Put
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word16Host(x))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord16host)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def putWord32host(x: int) -> Put:  #267 (line in Coconut source)
    """
    putWord32host :: Word32 -> Put
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word32Host(x))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord32host)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def putWord64host(x: int) -> Put:  #274 (line in Coconut source)
    """
    putWord64host :: Word64 -> Put
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64Host(x))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord64host)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def putInt16host(x: int) -> Put:  #281 (line in Coconut source)
    """
    putInt16host :: Int16 -> Put
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int16Host(x))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt16host)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def putInt32host(x: int) -> Put:  #288 (line in Coconut source)
    """
    putInt32host :: Int32 -> Put
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int32Host(x))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt32host)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def putInt64host(x: int) -> Put:  #295 (line in Coconut source)
    """
    putInt64host :: Int64 -> Put
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64Host(x))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt64host)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def putFloathost(x: float) -> Put:  #302 (line in Coconut source)
    """
    putFloathost :: Float -> Put
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(floatHost(x))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloathost)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def putDoublehost(x: float) -> Put:  #309 (line in Coconut source)
    """
    putDoublehost :: Double -> Put
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(doubleHost(x))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoublehost)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def putWordhost(x: int) -> Put:  #316 (line in Coconut source)
    """
    putWordhost :: Word -> Put
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64Host(x))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWordhost)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def putInthost(x: int) -> Put:  #323 (line in Coconut source)
    """
    putInthost :: Int -> Put
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64Host(x))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInthost)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def putCharUtf8(x: str) -> Put:  #330 (line in Coconut source)
    """
    putCharUtf8 :: Char -> Put
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(charUtf8(x))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCharUtf8)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def putStringUtf8(x: str) -> Put:  #337 (line in Coconut source)
    """
    putStringUtf8 :: String -> Put
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(stringUtf8(x))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStringUtf8)  #337 (line in Coconut source)


__all__ = [  #344 (line in Coconut source)
    "PutM",  #345 (line in Coconut source)
    "Put",  #346 (line in Coconut source)
    "asPutM",  #347 (line in Coconut source)
    "runPut",  #348 (line in Coconut source)
    "runPutM",  #349 (line in Coconut source)
    "execPut",  #350 (line in Coconut source)
    "putBuilder",  #351 (line in Coconut source)
    "putByteString",  #352 (line in Coconut source)
    "putLazyByteString",  #353 (line in Coconut source)
    "putShortByteString",  #354 (line in Coconut source)
    "flush",  #355 (line in Coconut source)
    "putWord8",  #356 (line in Coconut source)
    "putInt8",  #357 (line in Coconut source)
    "putWord16be",  #358 (line in Coconut source)
    "putWord32be",  #359 (line in Coconut source)
    "putWord64be",  #360 (line in Coconut source)
    "putInt16be",  #361 (line in Coconut source)
    "putInt32be",  #362 (line in Coconut source)
    "putInt64be",  #363 (line in Coconut source)
    "putFloatbe",  #364 (line in Coconut source)
    "putDoublebe",  #365 (line in Coconut source)
    "putWord16le",  #366 (line in Coconut source)
    "putWord32le",  #367 (line in Coconut source)
    "putWord64le",  #368 (line in Coconut source)
    "putInt16le",  #369 (line in Coconut source)
    "putInt32le",  #370 (line in Coconut source)
    "putInt64le",  #371 (line in Coconut source)
    "putFloatle",  #372 (line in Coconut source)
    "putDoublele",  #373 (line in Coconut source)
    "putWord16host",  #374 (line in Coconut source)
    "putWord32host",  #375 (line in Coconut source)
    "putWord64host",  #376 (line in Coconut source)
    "putInt16host",  #377 (line in Coconut source)
    "putInt32host",  #378 (line in Coconut source)
    "putInt64host",  #379 (line in Coconut source)
    "putFloathost",  #380 (line in Coconut source)
    "putDoublehost",  #381 (line in Coconut source)
    "putWordhost",  #382 (line in Coconut source)
    "putInthost",  #383 (line in Coconut source)
    "putCharUtf8",  #384 (line in Coconut source)
    "putStringUtf8"]  #385 (line in Coconut source)
