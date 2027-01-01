#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c8bed3f

# Compiled with Coconut version 3.4.0-post_dev142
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

    runPut(packet(1, b"abc")) == b"\\x01\\x00\\x03abc"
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #71 (line in Coconut source)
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
    class _coconut_data_fields_PutM(_coconut.NamedTuple("PutM", [("result", '_coconut_typevar_A_0'), ("builder", 'Builder')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        result: _coconut_typevar_A_0  #54 (line in Coconut source)
        builder: Builder  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, builder,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #54 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #54 (line in Coconut source)
        __iter_getitem__ = None  #54 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __pure__(x: T.Any) -> PutM[T.Any]:  #61 (line in Coconut source)
        return PutM(x, _empty)  #61 (line in Coconut source)


    def __fmap__(  #63 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PutM[_coconut_typevar_B_0]:  #64 (line in Coconut source)
        return PutM(  #63 (line in Coconut source)
            func(self.result), self.builder)  #64 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], PutM[_coconut_typevar_B_1]]) -> PutM[_coconut_typevar_B_1]:  #67 (line in Coconut source)
        _coconut_where_more_0 = asPutM(func(self.result))  #69 (line in Coconut source)

        return PutM(_coconut_where_more_0.result, self.builder.__mappend__(_coconut_where_more_0.builder))  #68 (line in Coconut source)


    def __mappend__(self, other: PutM[_coconut_typevar_B_2]) -> PutM[_coconut_typevar_B_2]:  #71 (line in Coconut source)
        return PutM(other.result, self.builder.__mappend__(other.builder))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __mempty__() -> PutM[Unit]:  #75 (line in Coconut source)
        return PutM((), _empty)  #75 (line in Coconut source)


    def __repr__(self) -> str:  #77 (line in Coconut source)
        return f"<PutM {self.result!r} {self.builder!r}>"  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'builder'))  #77 (line in Coconut source)

if TYPE_CHECKING:  #80 (line in Coconut source)
    Put = _coconut.TypeAliasType("Put", 'PutM[Unit]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    Put = _coconut_type_alias('Put', 'PutM[Unit]', _coconut.globals())  #80 (line in Coconut source)


_empty: Builder = byteString(b"")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def asPutM(m: T.Any) -> PutM[T.Any]:  #85 (line in Coconut source)
    """
    asPutM :: PutM a -> PutM a
    -- resolves placeholders like pure(x) to PutM
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, PutM.__pure__(()))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPutM)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def runPut(m: PutM[T.Any]) -> bytes:  #93 (line in Coconut source)
    """
    runPut :: Put -> ByteString
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(execPut(m).build)()  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPut)  #93 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #100 (line in Coconut source)

def runPutM(m: PutM[_coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, bytes]):  #100 (line in Coconut source)
    """
    runPutM :: PutM a -> (a, ByteString)
    """  #103 (line in Coconut source)
    return (asPutM(m).result, runPut(m))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPutM)  #100 (line in Coconut source)


def execPut(m: PutM[T.Any]) -> Builder:  #107 (line in Coconut source)
    """
    execPut :: PutM a -> Builder
    """  #110 (line in Coconut source)
    return asPutM(m).builder  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execPut)  #107 (line in Coconut source)


def putBuilder(builder: Builder) -> Put:  #114 (line in Coconut source)
    """
    putBuilder :: Builder -> Put
    """  #117 (line in Coconut source)
    return PutM((), builder)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putBuilder)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def putByteString(bs: bytes) -> Put:  #121 (line in Coconut source)
    """
    putByteString :: ByteString -> Put
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(byteString(bs))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putByteString)  #121 (line in Coconut source)


putLazyByteString = putByteString  #128 (line in Coconut source)
putShortByteString = putByteString  #129 (line in Coconut source)

#: flush :: Put
#: -- starts a new chunk in Haskell, and does nothing here
flush: Put = putBuilder(_empty)  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def putWord8(x: int) -> Put:  #136 (line in Coconut source)
    """
    putWord8 :: Word8 -> Put
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word8(x))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord8)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def putInt8(x: int) -> Put:  #143 (line in Coconut source)
    """
    putInt8 :: Int8 -> Put
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int8(x))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt8)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def putWord16be(x: int) -> Put:  #150 (line in Coconut source)
    """
    putWord16be :: Word16 -> Put
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word16BE(x))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord16be)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def putWord32be(x: int) -> Put:  #157 (line in Coconut source)
    """
    putWord32be :: Word32 -> Put
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word32BE(x))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord32be)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def putWord64be(x: int) -> Put:  #164 (line in Coconut source)
    """
    putWord64be :: Word64 -> Put
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64BE(x))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord64be)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def putInt16be(x: int) -> Put:  #171 (line in Coconut source)
    """
    putInt16be :: Int16 -> Put
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int16BE(x))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt16be)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def putInt32be(x: int) -> Put:  #178 (line in Coconut source)
    """
    putInt32be :: Int32 -> Put
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int32BE(x))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt32be)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def putInt64be(x: int) -> Put:  #185 (line in Coconut source)
    """
    putInt64be :: Int64 -> Put
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64BE(x))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt64be)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def putFloatbe(x: float) -> Put:  #192 (line in Coconut source)
    """
    putFloatbe :: Float -> Put
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(floatBE(x))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloatbe)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def putDoublebe(x: float) -> Put:  #199 (line in Coconut source)
    """
    putDoublebe :: Double -> Put
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(doubleBE(x))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoublebe)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def putWord16le(x: int) -> Put:  #206 (line in Coconut source)
    """
    putWord16le :: Word16 -> Put
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word16LE(x))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord16le)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def putWord32le(x: int) -> Put:  #213 (line in Coconut source)
    """
    putWord32le :: Word32 -> Put
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word32LE(x))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord32le)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def putWord64le(x: int) -> Put:  #220 (line in Coconut source)
    """
    putWord64le :: Word64 -> Put
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64LE(x))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord64le)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def putInt16le(x: int) -> Put:  #227 (line in Coconut source)
    """
    putInt16le :: Int16 -> Put
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int16LE(x))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt16le)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def putInt32le(x: int) -> Put:  #234 (line in Coconut source)
    """
    putInt32le :: Int32 -> Put
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int32LE(x))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt32le)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def putInt64le(x: int) -> Put:  #241 (line in Coconut source)
    """
    putInt64le :: Int64 -> Put
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64LE(x))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt64le)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def putFloatle(x: float) -> Put:  #248 (line in Coconut source)
    """
    putFloatle :: Float -> Put
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(floatLE(x))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloatle)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def putDoublele(x: float) -> Put:  #255 (line in Coconut source)
    """
    putDoublele :: Double -> Put
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(doubleLE(x))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoublele)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def putWord16host(x: int) -> Put:  #262 (line in Coconut source)
    """
    putWord16host :: Word16 -> Put
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word16Host(x))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord16host)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def putWord32host(x: int) -> Put:  #269 (line in Coconut source)
    """
    putWord32host :: Word32 -> Put
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word32Host(x))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord32host)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def putWord64host(x: int) -> Put:  #276 (line in Coconut source)
    """
    putWord64host :: Word64 -> Put
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64Host(x))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWord64host)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def putInt16host(x: int) -> Put:  #283 (line in Coconut source)
    """
    putInt16host :: Int16 -> Put
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int16Host(x))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt16host)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def putInt32host(x: int) -> Put:  #290 (line in Coconut source)
    """
    putInt32host :: Int32 -> Put
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int32Host(x))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt32host)  #290 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def putInt64host(x: int) -> Put:  #297 (line in Coconut source)
    """
    putInt64host :: Int64 -> Put
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64Host(x))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInt64host)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def putFloathost(x: float) -> Put:  #304 (line in Coconut source)
    """
    putFloathost :: Float -> Put
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(floatHost(x))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putFloathost)  #304 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def putDoublehost(x: float) -> Put:  #311 (line in Coconut source)
    """
    putDoublehost :: Double -> Put
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(doubleHost(x))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoublehost)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def putWordhost(x: int) -> Put:  #318 (line in Coconut source)
    """
    putWordhost :: Word -> Put
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(word64Host(x))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWordhost)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def putInthost(x: int) -> Put:  #325 (line in Coconut source)
    """
    putInthost :: Int -> Put
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(int64Host(x))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInthost)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def putCharUtf8(x: str) -> Put:  #332 (line in Coconut source)
    """
    putCharUtf8 :: Char -> Put
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(charUtf8(x))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCharUtf8)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def putStringUtf8(x: str) -> Put:  #339 (line in Coconut source)
    """
    putStringUtf8 :: String -> Put
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(putBuilder)(stringUtf8(x))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStringUtf8)  #339 (line in Coconut source)


__all__ = [  #346 (line in Coconut source)
    "PutM",  #347 (line in Coconut source)
    "Put",  #348 (line in Coconut source)
    "asPutM",  #349 (line in Coconut source)
    "runPut",  #350 (line in Coconut source)
    "runPutM",  #351 (line in Coconut source)
    "execPut",  #352 (line in Coconut source)
    "putBuilder",  #353 (line in Coconut source)
    "putByteString",  #354 (line in Coconut source)
    "putLazyByteString",  #355 (line in Coconut source)
    "putShortByteString",  #356 (line in Coconut source)
    "flush",  #357 (line in Coconut source)
    "putWord8",  #358 (line in Coconut source)
    "putInt8",  #359 (line in Coconut source)
    "putWord16be",  #360 (line in Coconut source)
    "putWord32be",  #361 (line in Coconut source)
    "putWord64be",  #362 (line in Coconut source)
    "putInt16be",  #363 (line in Coconut source)
    "putInt32be",  #364 (line in Coconut source)
    "putInt64be",  #365 (line in Coconut source)
    "putFloatbe",  #366 (line in Coconut source)
    "putDoublebe",  #367 (line in Coconut source)
    "putWord16le",  #368 (line in Coconut source)
    "putWord32le",  #369 (line in Coconut source)
    "putWord64le",  #370 (line in Coconut source)
    "putInt16le",  #371 (line in Coconut source)
    "putInt32le",  #372 (line in Coconut source)
    "putInt64le",  #373 (line in Coconut source)
    "putFloatle",  #374 (line in Coconut source)
    "putDoublele",  #375 (line in Coconut source)
    "putWord16host",  #376 (line in Coconut source)
    "putWord32host",  #377 (line in Coconut source)
    "putWord64host",  #378 (line in Coconut source)
    "putInt16host",  #379 (line in Coconut source)
    "putInt32host",  #380 (line in Coconut source)
    "putInt64host",  #381 (line in Coconut source)
    "putFloathost",  #382 (line in Coconut source)
    "putDoublehost",  #383 (line in Coconut source)
    "putWordhost",  #384 (line in Coconut source)
    "putInthost",  #385 (line in Coconut source)
    "putCharUtf8",  #386 (line in Coconut source)
    "putStringUtf8"]  #387 (line in Coconut source)
