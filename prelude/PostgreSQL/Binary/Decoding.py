#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf76873ab

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/PostgreSQL/Binary/Decoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
PostgreSQL.Binary.Decoding: values from the bytes that PostgreSQL has for
them. A Value is a function of those, which can raise a DecodingError.

    ints = array(dimensionArray(list, valueArray(int_)))
    valueParser(ints, b"...")  # Right([1, 2, 3])

Where Haskell's functions take one that runs a decoder so many times
(replicateM), these take one that makes a container of the results: list,
tuple, Seq, and so on.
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



import builtins as _builtins  #13 (line in Coconut source)
import io as _io  #14 (line in Coconut source)
import struct as _struct  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #19 (line in Coconut source)
from prelude.Data.Aeson.Types import Value as _JSON  #20 (line in Coconut source)
from prelude.Data.IP import IPv4  #21 (line in Coconut source)
from prelude.Data.IP import IPv6  #21 (line in Coconut source)
from prelude.Data.IP import AddrRange  #21 (line in Coconut source)
from prelude.Data.IP import makeAddrRange  #21 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #22 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #23 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #24 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #24 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #25 (line in Coconut source)
from prelude.Data.UUID import UUID  #28 (line in Coconut source)
from prelude.PostgreSQL.Binary.Encoding import _MICROS_OF_DAY  #29 (line in Coconut source)
from prelude.PostgreSQL.Binary.Encoding import EPOCH  #29 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import AnyRange  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Bound  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Empty  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Excl  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Incl  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Inf  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Multirange  #30 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Range  #30 (line in Coconut source)


class DecodingError(ValueError):  #35 (line in Coconut source)
    """Bytes that aren't a value of the type that was expected."""  #36 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.typing.Tuple['_coconut.typing.Callable[[bytes], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('run',)  #39 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[bytes], _coconut_typevar_A_0]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[bytes], _coconut_typevar_A_0]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.NamedTuple("Value", [("run", '_coconut.typing.Callable[[bytes], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Value(_coconut_data_fields_Value[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    type Value a = BinaryParser a
    -- what makes a value from all of its bytes
    """  #43 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('run',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        run: _coconut.typing.Callable[[bytes], _coconut_typevar_A_0]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Value[_coconut_typevar_B_0]:  #45 (line in Coconut source)
        run = self.run  #46 (line in Coconut source)
        return Value(lambda bs: func(run(bs)))  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #47 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def valueParser(value: Value[_coconut_typevar_A_1], bs: bytes) -> Either[str, _coconut_typevar_A_1]:  #50 (line in Coconut source)
    """
    valueParser :: Value a -> ByteString -> Either Text a
    """  #53 (line in Coconut source)
    try:  #54 (line in Coconut source)
        return Right(value.run(bs))  #55 (line in Coconut source)
    except DecodingError as err:  #56 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueParser)  #50 (line in Coconut source)


def _failed(problem: str) -> T.NoReturn:  #60 (line in Coconut source)
    raise DecodingError(problem)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #60 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

def fn(func: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_2]]) -> Value[_coconut_typevar_A_2]:  #64 (line in Coconut source)
    """
    fn :: (ByteString -> Either Text a) -> Value a
    """  #67 (line in Coconut source)
    return Value(lambda bs: either(_failed, ident, func(bs)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fn)  #64 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #71 (line in Coconut source)

def refine(func: _coconut.typing.Callable[[_coconut_typevar_A_3], Either[str, _coconut_typevar_B_1]], value: Value[_coconut_typevar_A_3]) -> Value[_coconut_typevar_B_1]:  #71 (line in Coconut source)
    """
    refine :: (a -> Either Text b) -> Value a -> Value b
    """  #74 (line in Coconut source)
    return Value(lambda bs: either(_failed, ident, func(value.run(bs))))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine)  #71 (line in Coconut source)


def _unpacked(form: str, name: str) -> Value[T.Any]:  #78 (line in Coconut source)
    """A number of a given size."""  #79 (line in Coconut source)
    packed = _struct.Struct(form)  #80 (line in Coconut source)

    def run(bs: bytes) -> T.Any:  #82 (line in Coconut source)
        if len(bs) != packed.size:  #83 (line in Coconut source)
            raise DecodingError(f"{name} has {packed.size} bytes, and not {len(bs)}")  #84 (line in Coconut source)
        return packed.unpack(bs)[0]  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bytes": lambda: bytes, "T": lambda: T})  #82 (line in Coconut source)


    return Value(run)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpacked)  #78 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _int(bs: bytes) -> int:  #90 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(bs, "big", signed=True)  #90 (line in Coconut source)


#: int :: (Integral a, Bits a) => Value a -- of any size
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int)  #90 (line in Coconut source)


int_: Value[int] = Value(_int)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

#: float4 :: Value Float
float4: Value[float] = _unpacked(">f", "float4")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

#: float8 :: Value Double
float8: Value[float] = _unpacked(">d", "float8")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

#: bool :: Value Bool
bool: Value[_builtins.bool] = Value(lambda bs: bs == b"\1")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _numeric(bs: bytes) -> Scientific:  #106 (line in Coconut source)
    size, point, sign, _ = _struct.unpack_from(">HhHH", bs)  #107 (line in Coconut source)
    digits = _struct.unpack_from(f">{size}H", bs, 8)  #108 (line in Coconut source)
    if sign not in (0, 0x4000):  #109 (line in Coconut source)
        raise DecodingError({0xC000: "NAN sign", 0xD000: "Infinity sign", 0xF000: "-Infinity sign"}.get(  #110 (line in Coconut source)
            sign, f"Unexpected sign code: {sign}"))  #111 (line in Coconut source)
    whole = reduce(lambda n, digit: n * 10000 + digit, digits, 0)  #113 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(-whole if sign else whole, (point + 1 - size) * 4)  #114 (line in Coconut source)


#: numeric :: Value Scientific
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeric)  #106 (line in Coconut source)


numeric: Value[Scientific] = Value(_numeric)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)

#: uuid :: Value UUID
uuid: Value[UUID] = Value(lambda bs: UUID(int.from_bytes(bs, "big")))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _inet(bs: bytes) -> AddrRange[T.Any]:  #124 (line in Coconut source)
    family, length, _, _ = bs[:4]  #125 (line in Coconut source)
    word = int.from_bytes(bs[4:], "big")  #126 (line in Coconut source)
    if family not in (2, 3):  #127 (line in Coconut source)
        raise DecodingError(f"Unknown address family: {family}")  #128 (line in Coconut source)
    return _coconut_tail_call_of(makeAddrRange)((IPv4 if family == 2 else IPv6)(word), length)  #129 (line in Coconut source)


#: inet :: Value IPRange
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inet)  #124 (line in Coconut source)


inet: Value[AddrRange[T.Any]] = Value(_inet)  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)

#: macaddr :: Value (Word8, Word8, Word8, Word8, Word8, Word8)
macaddr: Value[T.Tuple[int, ...]] = Value(tuple)  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


def _text(bs: bytes) -> str:  #139 (line in Coconut source)
    try:  #140 (line in Coconut source)
        return bs.decode()  #141 (line in Coconut source)
    except UnicodeDecodeError as err:  #142 (line in Coconut source)
        raise DecodingError(  #143 (line in Coconut source)
            f"Failed to decode the following bytes in UTF-8: {bs!r}"  #144 (line in Coconut source)
            ) from err  #145 (line in Coconut source)


#: text_strict :: Value Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #139 (line in Coconut source)


text_strict: Value[str] = Value(_text)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

#: text_lazy :: Value L.Text
text_lazy = text_strict  #152 (line in Coconut source)


def _char(bs: bytes) -> str:  #155 (line in Coconut source)
    found = _text(bs)  #156 (line in Coconut source)
    if len(found) != 1:  #157 (line in Coconut source)
        raise DecodingError("Consumed too much" if found else "Empty input")  #158 (line in Coconut source)
    return found  #159 (line in Coconut source)


#: char :: Value Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char)  #155 (line in Coconut source)


char: Value[str] = Value(_char)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)

#: bytea_strict :: Value ByteString
bytea_strict: Value[bytes] = Value(ident)  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)

#: bytea_lazy :: Value L.ByteString
bytea_lazy = bytea_strict  #169 (line in Coconut source)


# JSON:


#: json_bytes :: (ByteString -> Either Text a) -> Value a
json_bytes = fn  #176 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def jsonb_bytes(func: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_4]]) -> Value[_coconut_typevar_A_4]:  #179 (line in Coconut source)
    """
    jsonb_bytes :: (ByteString -> Either Text a) -> Value a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(fn)(lambda bs: func(bs[1:]) if bs else Left("Empty input"))  #183 (line in Coconut source)


#: json_ast :: Value Aeson.Value
if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonb_bytes)  #179 (line in Coconut source)


json_ast: Value[_JSON] = json_bytes(_coconut_partial(eitherDecode, _JSON))  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)

#: jsonb_ast :: Value Aeson.Value
jsonb_ast: Value[_JSON] = jsonb_bytes(_coconut_partial(eitherDecode, _JSON))  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


# Times:


def _seconds(bs: bytes) -> int:  #196 (line in Coconut source)
    return round(float8.run(bs) * 10**6)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _tod(micros: int) -> TimeOfDay:  #199 (line in Coconut source)
    return _coconut_tail_call_of(timeToTimeOfDay)(DiffTime(micros * 10**6))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tod)  #199 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _local(micros: int) -> LocalTime:  #202 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_rest_0 = divmod(micros, _MICROS_OF_DAY)  #204 (line in Coconut source)


    return _coconut_tail_call_of(LocalTime)(Day(EPOCH + _coconut_where_days_0), _tod(_coconut_where_rest_0))  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local)  #202 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _utc(micros: int) -> UTCTime:  #207 (line in Coconut source)
    _coconut_where_days_1, _coconut_where_rest_1 = divmod(micros, _MICROS_OF_DAY)  #209 (line in Coconut source)


    return _coconut_tail_call_of(UTCTime)(Day(EPOCH + _coconut_where_days_1), DiffTime(_coconut_where_rest_1 * 10**6))  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #207 (line in Coconut source)


def _zoned(micros: _coconut.typing.Callable[[bytes], int], bs: bytes) -> (_coconut.typing.Tuple[TimeOfDay, TimeZone]):  #212 (line in Coconut source)
    return (_tod(micros(bs[:8])), minutesToTimeZone(-(_int(bs[8:]) // 60)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zoned)  #212 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _interval(micros: _coconut.typing.Callable[[bytes], int], bs: bytes) -> DiffTime:  #216 (line in Coconut source)
    return _coconut_tail_call_of(DiffTime)(  #217 (line in Coconut source)
        (micros(bs[:8]) + _MICROS_OF_DAY * (_int(bs[8:12]) + 31 * _int(bs[12:]))) * 10**6)  #218 (line in Coconut source)


#: date :: Value Day
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interval)  #216 (line in Coconut source)


date: Value[Day] = Value(lambda bs: Day(EPOCH + _int(bs)))  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)

#: time_int, time_float :: Value TimeOfDay
time_int: Value[TimeOfDay] = Value(_coconut_base_compose(_int, (_tod, 0, False)))  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)
time_float: Value[TimeOfDay] = Value(_coconut_base_compose(_seconds, (_tod, 0, False)))  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)

#: timetz_int, timetz_float :: Value (TimeOfDay, TimeZone)
timetz_int: Value[(_coconut.typing.Tuple[TimeOfDay, TimeZone])] = Value(_coconut_partial(_zoned, _int))  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
timetz_float: Value[(_coconut.typing.Tuple[TimeOfDay, TimeZone])] = Value(_coconut_partial(_zoned, _seconds))  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)

#: timestamp_int, timestamp_float :: Value LocalTime
timestamp_int: Value[LocalTime] = Value(_coconut_base_compose(_int, (_local, 0, False)))  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)
timestamp_float: Value[LocalTime] = Value(_coconut_base_compose(_seconds, (_local, 0, False)))  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)

#: timestamptz_int, timestamptz_float :: Value UTCTime
timestamptz_int: Value[UTCTime] = Value(_coconut_base_compose(_int, (_utc, 0, False)))  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
timestamptz_float: Value[UTCTime] = Value(_coconut_base_compose(_seconds, (_utc, 0, False)))  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)

#: interval_int, interval_float :: Value DiffTime -- where a month is 31 days
interval_int: Value[DiffTime] = Value(_coconut_partial(_interval, _int))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)
interval_float: Value[DiffTime] = Value(_coconut_partial(_interval, _seconds))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)


# What holds other values:


#: reads so many bytes
if TYPE_CHECKING:  #250 (line in Coconut source)
    _Read = _coconut.TypeAliasType("_Read", '_coconut.typing.Callable[[int], bytes]')  # type: _coconut.typing.TypeAlias  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    _Read = _coconut_type_alias('_Read', '_coconut.typing.Callable[[int], bytes]', _coconut.globals())  #250 (line in Coconut source)



def _take(read: _Read, size: int) -> bytes:  #253 (line in Coconut source)
    found = read(size)  #254 (line in Coconut source)
    if len(found) != size:  #255 (line in Coconut source)
        raise DecodingError("not enough input")  #256 (line in Coconut source)
    return found  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_take)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _next_int(read: _Read) -> int:  #260 (line in Coconut source)
    return _coconut_tail_call_of(_int)(_take(read, 4))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_int)  #260 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def _content(value: Value[_coconut_typevar_A_5], read: _Read) -> Maybe[_coconut_typevar_A_5]:  #263 (line in Coconut source)
    """What's next, which has its length first."""  #264 (line in Coconut source)
    size = _next_int(read)  #265 (line in Coconut source)
    if size < 0:  #266 (line in Coconut source)
        return nothing  #266 (line in Coconut source)
    return _coconut_tail_call_of(Just)(value.run(_take(read, size)))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #263 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _not_null(x: Maybe[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #269 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #269 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #269 (line in Coconut source)
                pass  #269 (line in Coconut source)
            else:  #269 (line in Coconut source)
                _coconut.match_must_be_total(x)  #269 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #271 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #271 (line in Coconut source)
            return _coconut_case_x_0  #271 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #272 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #272 (line in Coconut source)
            return _failed("Unexpected NULL")  #272 (line in Coconut source)


        raise _coconut.NotImplementedError  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('1 x')  #269 (line in Coconut source)
    def _not_null(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #271 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #271 (line in Coconut source)
                        _coconut_match_check_0 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                x = _coconut_match_set_name_x  #271 (line in Coconut source)

                return x  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #272 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_0 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #272 (line in Coconut source)
                        _coconut_match_check_0 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)

                return _coconut_tail_call_of(_failed)("Unexpected NULL")  #272 (line in Coconut source)



        if not _coconut_match_check_0:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not_null[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #269 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #281 (line in Coconut source)
if TYPE_CHECKING:  #275 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Sequence[int], _Read], _coconut_typevar_A_7]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #275 (line in Coconut source)
        __match_args__ = ('run',)  #275 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_coconut.typing.Sequence[int], _Read], _coconut_typevar_A_7]'):  #275 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #275 (line in Coconut source)
        @_coconut.property  #275 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut.typing.Sequence[int], _Read], _coconut_typevar_A_7]':  #275 (line in Coconut source)
            raise _coconut.NotImplementedError()  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.NamedTuple("Array", [("run", '_coconut.typing.Callable[[_coconut.typing.Sequence[int], _Read], _coconut_typevar_A_7]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #275 (line in Coconut source)
        __slots__ = ()  #275 (line in Coconut source)
class Array(_coconut_data_fields_Array[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #275 (line in Coconut source)
    """
    data Array a
    -- what makes an array, or something in one, given the sizes of its dimensions
    """  #279 (line in Coconut source)

    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('run',)  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        run: _coconut.typing.Callable[[_coconut.typing.Sequence[int], _Read], _coconut_typevar_A_7]  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_2]) -> Array[_coconut_typevar_B_2]:  #281 (line in Coconut source)
        run = self.run  #282 (line in Coconut source)
        return Array(lambda sizes, read: func(run(sizes, read)))  #283 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #283 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #286 (line in Coconut source)

def valueArray(value: Value[_coconut_typevar_A_8]) -> Array[_coconut_typevar_A_8]:  #286 (line in Coconut source)
    """
    valueArray :: Value a -> Array a
    -- an element
    """  #290 (line in Coconut source)
    return Array(lambda _sizes, read: _not_null(_content(value, read)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueArray)  #286 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #294 (line in Coconut source)

def nullableValueArray(value: Value[_coconut_typevar_A_9]) -> Array[Maybe[_coconut_typevar_A_9]]:  #294 (line in Coconut source)
    """
    nullableValueArray :: Value a -> Array (Maybe a)
    """  #297 (line in Coconut source)
    return Array(lambda _sizes, read: _content(value, read))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullableValueArray)  #294 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #301 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #301 (line in Coconut source)

def dimensionArray(make: _coconut.typing.Callable[[_coconut.typing.Iterable[_coconut_typevar_A_10]], _coconut_typevar_B_3], element: Array[_coconut_typevar_A_10]) -> Array[_coconut_typevar_B_3]:  #301 (line in Coconut source)
    """
    dimensionArray :: (forall m. Monad m => Int -> m a -> m b) -> Array a -> Array b
    """  #304 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def run(sizes: _coconut.typing.Sequence[int], read: _Read) -> _coconut_typevar_B_3:  #306 (line in Coconut source)
        size, *others = sizes or _failed("A missing dimension length")  #307 (line in Coconut source)
        return _coconut_tail_call_of(make)([element.run(others, read) for _ in range(size)])  #308 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "_Read": lambda: _Read, "_coconut_typevar_B_3": lambda: _coconut_typevar_B_3})  #306 (line in Coconut source)


    return Array(run)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensionArray)  #301 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #313 (line in Coconut source)

def array(contents: Array[_coconut_typevar_A_11]) -> Value[_coconut_typevar_A_11]:  #313 (line in Coconut source)
    """
    array :: Array a -> Value a
    """  #316 (line in Coconut source)

    @_coconut_tco  #318 (line in Coconut source)
    def run(bs: bytes) -> _coconut_typevar_A_11:  #318 (line in Coconut source)
        read = _io.BytesIO(bs).read  #319 (line in Coconut source)
        number, _, _ = (_next_int(read) for _ in range(3))  #320 (line in Coconut source)
        sizes = [_struct.unpack(">ii", _take(read, 8))[0] for _ in range(number)]  #321 (line in Coconut source)
        return _coconut_tail_call_of(contents.run)(sizes or [0,], read)  #322 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bytes": lambda: bytes, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11})  #318 (line in Coconut source)


    return Value(run)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #313 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #327 (line in Coconut source)

def hstore(  #327 (line in Coconut source)
    make: _coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_0, Maybe[_coconut_typevar_V_0]])]], _coconut_typevar_A_12],  #328 (line in Coconut source)
    key: Value[_coconut_typevar_K_0],  #329 (line in Coconut source)
    value: Value[_coconut_typevar_V_0]  #330 (line in Coconut source)
    ) -> Value[_coconut_typevar_A_12]:  #331 (line in Coconut source)
    """
    hstore :: (forall m. Monad m => Int -> m (k, Maybe v) -> m r) -> Value k -> Value v -> Value r
    """  #334 (line in Coconut source)

    @_coconut_tco  #336 (line in Coconut source)
    def run(bs: bytes) -> _coconut_typevar_A_12:  #336 (line in Coconut source)
        read = _io.BytesIO(bs).read  #337 (line in Coconut source)
        return _coconut_tail_call_of(make)([  #338 (line in Coconut source)
            (_not_null(_content(key, read)), _content(value, read))  #339 (line in Coconut source)
            for _ in range(_next_int(read))])  #340 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bytes": lambda: bytes, "_coconut_typevar_A_12": lambda: _coconut_typevar_A_12})  #336 (line in Coconut source)


    return Value(run)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hstore)  #327 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #346 (line in Coconut source)

def enum(mapping: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_13]]) -> Value[_coconut_typevar_A_13]:  #346 (line in Coconut source)
    """
    enum :: (Text -> Maybe a) -> Value a
    """  #349 (line in Coconut source)
    return Value(lambda bs: _mapped(mapping, _text(bs)))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #346 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def _mapped(mapping: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_14]], name: str) -> _coconut_typevar_A_14:  #353 (line in Coconut source)
    _coconut_where_found_0 = mapping(name)  #356 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Just):  #354 (line in Coconut source)
        return _coconut_where_found_0.x  #354 (line in Coconut source)
    return _coconut_tail_call_of(_failed)(f'No mapping for text "{name}"')  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #353 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #359 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #366 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #371 (line in Coconut source)
if TYPE_CHECKING:  #359 (line in Coconut source)
    class _coconut_data_fields_Composite(_coconut.typing.Tuple['int', '_coconut.typing.Callable[[int, _Read], _coconut_typevar_A_15]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_15]):  #359 (line in Coconut source)
        __match_args__ = ('size', 'run')  #359 (line in Coconut source)
        def __new__(cls, size: 'int', run: '_coconut.typing.Callable[[int, _Read], _coconut_typevar_A_15]'):  #359 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #359 (line in Coconut source)
        @_coconut.property  #359 (line in Coconut source)
        def size(self) -> 'int':  #359 (line in Coconut source)
            raise _coconut.NotImplementedError()  #359 (line in Coconut source)
        @_coconut.property  #359 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[int, _Read], _coconut_typevar_A_15]':  #359 (line in Coconut source)
            raise _coconut.NotImplementedError()  #359 (line in Coconut source)
else:  #359 (line in Coconut source)
    class _coconut_data_fields_Composite(_coconut.NamedTuple("Composite", [("size", 'int'), ("run", '_coconut.typing.Callable[[int, _Read], _coconut_typevar_A_15]')]), _coconut.typing.Generic[_coconut_typevar_A_15]):  #359 (line in Coconut source)
        __slots__ = ()  #359 (line in Coconut source)
class Composite(_coconut_data_fields_Composite[_coconut_typevar_A_15], _coconut.typing.Generic[_coconut_typevar_A_15]):  #359 (line in Coconut source)
    """
    data Composite a
    -- what makes something from some of a row's fields, an Applicative that
    --  goes from one to the next
    """  #364 (line in Coconut source)

    __slots__ = ()  #359 (line in Coconut source)
    _coconut_is_data = True  #359 (line in Coconut source)
    __match_args__ = ('size', 'run')  #359 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #359 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #359 (line in Coconut source)
    def __eq__(self, other):  #359 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #359 (line in Coconut source)
    def __hash__(self):  #359 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #359 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        size: int  #359 (line in Coconut source)
        run: _coconut.typing.Callable[[int, _Read], _coconut_typevar_A_15]  #359 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #359 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #359 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #359 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #359 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #359 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #359 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, run,) = _coconut.data_field_getters(2)  #359 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #359 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_15], _coconut_typevar_B_4]) -> Composite[_coconut_typevar_B_4]:  #366 (line in Coconut source)
        run = self.run  #367 (line in Coconut source)
        return Composite(self.size, lambda at, read: func(run(at, read)))  #368 (line in Coconut source)


    @staticmethod  #370 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_5) -> Composite[_coconut_typevar_B_5]:  #371 (line in Coconut source)
        return Composite(0, lambda _at, _read: x)  #371 (line in Coconut source)


    def __ap__(self, other: Composite[T.Any]) -> Composite[T.Any]:  #373 (line in Coconut source)
        size, run = self  #374 (line in Coconut source)
        return Composite(  #375 (line in Coconut source)
            size + other.size,  #376 (line in Coconut source)
            lambda at, read: T.cast(T.Any, run(at, read))(other.run(at + size, read)))  #377 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'run'))  #375 (line in Coconut source)

_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #381 (line in Coconut source)

def composite(fields: Composite[_coconut_typevar_A_16]) -> Value[_coconut_typevar_A_16]:  #381 (line in Coconut source)
    """
    composite :: Composite a -> Value a
    """  #384 (line in Coconut source)

    @_coconut_tco  #386 (line in Coconut source)
    def run(bs: bytes) -> _coconut_typevar_A_16:  #386 (line in Coconut source)
        read = _io.BytesIO(bs).read  #387 (line in Coconut source)
        size = _next_int(read)  #388 (line in Coconut source)
        if size != fields.size:  #389 (line in Coconut source)
            raise DecodingError(  #390 (line in Coconut source)
                f"Unexpected amount of fields available: {size}, expected {fields.size}")  #391 (line in Coconut source)
        return _coconut_tail_call_of(fields.run)(0, read)  #393 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bytes": lambda: bytes, "_coconut_typevar_A_16": lambda: _coconut_typevar_A_16})  #386 (line in Coconut source)


    return Value(run)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composite)  #381 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #398 (line in Coconut source)

def _field(oid: _coconut.typing.Optional[int], value: Value[_coconut_typevar_A_17], also: _coconut.typing.Sequence[int]=()) -> Composite[Maybe[_coconut_typevar_A_17]]:  #398 (line in Coconut source)
    """A field, whose type has to be oid if that's given (or one of also)."""  #399 (line in Coconut source)

    def run(at: int, read: _Read) -> Maybe[_coconut_typevar_A_17]:  #401 (line in Coconut source)
        try:  #402 (line in Coconut source)
            actual = _struct.unpack(">I", _take(read, 4))[0]  #403 (line in Coconut source)
            if oid is not None and oid != actual and actual not in also:  #404 (line in Coconut source)
                raise DecodingError(f"Unexpected OID: {actual}, expected {oid}")  #405 (line in Coconut source)
            return _content(value, read)  #406 (line in Coconut source)
        except DecodingError as err:  #407 (line in Coconut source)
            raise DecodingError(f"At field {at}: {err}") from err  #408 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"int": lambda: int, "_Read": lambda: _Read, "Maybe": lambda: Maybe, "_coconut_typevar_A_17": lambda: _coconut_typevar_A_17})  #401 (line in Coconut source)


    return Composite(1, run)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #398 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #413 (line in Coconut source)

def _required(field: Composite[Maybe[_coconut_typevar_A_18]]) -> Composite[_coconut_typevar_A_18]:  #413 (line in Coconut source)
    @_coconut_tco  #414 (line in Coconut source)
    def run(at: int, read: _Read) -> _coconut_typevar_A_18:  #414 (line in Coconut source)
        found = field.run(at, read)  #415 (line in Coconut source)
        if (isinstance)(found, Just):  #417 (line in Coconut source)
            return found.x  #417 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(f"At field {at}: Unexpected NULL")  #418 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"int": lambda: int, "_Read": lambda: _Read, "_coconut_typevar_A_18": lambda: _coconut_typevar_A_18})  #414 (line in Coconut source)


    return Composite(1, run)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #413 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #427 (line in Coconut source)
def nullableValueComposite(value: Value[_coconut_typevar_A_19]) -> Composite[Maybe[_coconut_typevar_A_19]]:  #424 (line in Coconut source)
    """
    nullableValueComposite :: Value a -> Composite (Maybe a)
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(_field)(None, value)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullableValueComposite)  #424 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #431 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def valueComposite(value: Value[_coconut_typevar_A_20]) -> Composite[_coconut_typevar_A_20]:  #431 (line in Coconut source)
    """
    valueComposite :: Value a -> Composite a
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(_required)(_field(None, value))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valueComposite)  #431 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def typedNullableValueComposite(  #438 (line in Coconut source)
    oid: int,  #439 (line in Coconut source)
    value: Value[_coconut_typevar_A_21],  #440 (line in Coconut source)
    also: _coconut.typing.Sequence[int]=()  #441 (line in Coconut source)
    ) -> Composite[Maybe[_coconut_typevar_A_21]]:  #442 (line in Coconut source)
    """
    typedNullableValueComposite :: Word32 -> Value a -> Composite (Maybe a)
    -- also checks the field's type, which can be one of also, too
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(_field)(oid, value, also)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typedNullableValueComposite)  #438 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #450 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def typedValueComposite(oid: int, value: Value[_coconut_typevar_A_22], also: _coconut.typing.Sequence[int]=()) -> Composite[_coconut_typevar_A_22]:  #450 (line in Coconut source)
    """
    typedValueComposite :: Word32 -> Value a -> Composite a
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(_required)(_field(oid, value, also))  #454 (line in Coconut source)


# Ranges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typedValueComposite)  #450 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #460 (line in Coconut source)

def range_(value: Value[_coconut_typevar_A_23]) -> Value[AnyRange[_coconut_typevar_A_23]]:  #460 (line in Coconut source)
    """
    range :: Value a -> Value (Range a)
    """  #463 (line in Coconut source)

    @_coconut_tco  #465 (line in Coconut source)
    def bound(read: _Read, is_infinite: int, is_included: int) -> Bound[_coconut_typevar_A_23]:  #465 (line in Coconut source)
        if is_infinite:  #466 (line in Coconut source)
            return _coconut_tail_call_of(Inf)()  #467 (line in Coconut source)
        found = _not_null(_content(value, read))  #468 (line in Coconut source)
        if is_included:  #469 (line in Coconut source)
            return _coconut_tail_call_of(Incl)(found)  #469 (line in Coconut source)
        return _coconut_tail_call_of(Excl)(found)  #469 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(bound, None, lambda: {"_Read": lambda: _Read, "int": lambda: int, "Bound": lambda: Bound, "_coconut_typevar_A_23": lambda: _coconut_typevar_A_23})  #465 (line in Coconut source)


    @_coconut_tco  #471 (line in Coconut source)
    def run(bs: bytes) -> AnyRange[_coconut_typevar_A_23]:  #471 (line in Coconut source)
        read = _io.BytesIO(bs).read  #472 (line in Coconut source)
        (flags,) = _take(read, 1)  #473 (line in Coconut source)
        if flags & 1:  #474 (line in Coconut source)
            return _coconut_tail_call_of(Empty)()  #475 (line in Coconut source)
        lower = bound(read, flags & 8, flags & 2)  #476 (line in Coconut source)
        return _coconut_tail_call_of(Range)(lower, bound(read, flags & 16, flags & 4))  #477 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bytes": lambda: bytes, "AnyRange": lambda: AnyRange, "_coconut_typevar_A_23": lambda: _coconut_typevar_A_23})  #471 (line in Coconut source)


    return Value(run)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(range_)  #460 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #482 (line in Coconut source)

def multirange(value: Value[_coconut_typevar_A_24]) -> Value[Multirange[_coconut_typevar_A_24]]:  #482 (line in Coconut source)
    """
    multirange :: Value a -> Value (Multirange a)
    """  #485 (line in Coconut source)
    one = range_(value)  #486 (line in Coconut source)

    def run(bs: bytes) -> Multirange[_coconut_typevar_A_24]:  #488 (line in Coconut source)
        read = _io.BytesIO(bs).read  #489 (line in Coconut source)
        return [_not_null(_content(one, read)) for _ in range(_next_int(read))]  #490 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bytes": lambda: bytes, "Multirange": lambda: Multirange, "_coconut_typevar_A_24": lambda: _coconut_typevar_A_24})  #488 (line in Coconut source)


    return Value(run)  #492 (line in Coconut source)


#: int4range :: Value (Range Int32)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(multirange)  #482 (line in Coconut source)


int4range: Value[AnyRange[int]] = range_(int_)  #496 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #496 (line in Coconut source)
#: int8range :: Value (Range Int64)
int8range: Value[AnyRange[int]] = range_(int_)  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #498 (line in Coconut source)
#: numrange :: Value (Range Scientific)
numrange: Value[AnyRange[Scientific]] = range_(numeric)  #500 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #500 (line in Coconut source)
#: tsrange_int :: Value (Range LocalTime)
tsrange_int: Value[AnyRange[LocalTime]] = range_(timestamp_int)  #502 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #502 (line in Coconut source)
#: tsrange_float :: Value (Range LocalTime)
tsrange_float: Value[AnyRange[LocalTime]] = range_(timestamp_float)  #504 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #504 (line in Coconut source)
#: tstzrange_int :: Value (Range UTCTime)
tstzrange_int: Value[AnyRange[UTCTime]] = range_(timestamptz_int)  #506 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #506 (line in Coconut source)
#: tstzrange_float :: Value (Range UTCTime)
tstzrange_float: Value[AnyRange[UTCTime]] = range_(timestamptz_float)  #508 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #508 (line in Coconut source)
#: daterange :: Value (Range Day)
daterange: Value[AnyRange[Day]] = range_(date)  #510 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #510 (line in Coconut source)

#: int4multirange :: Value (Multirange Int32)
int4multirange: Value[Multirange[int]] = multirange(int_)  #513 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #513 (line in Coconut source)
#: int8multirange :: Value (Multirange Int64)
int8multirange: Value[Multirange[int]] = multirange(int_)  #515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)
#: nummultirange :: Value (Multirange Scientific)
nummultirange: Value[Multirange[Scientific]] = multirange(numeric)  #517 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #517 (line in Coconut source)
#: tsmultirange_int :: Value (Multirange LocalTime)
tsmultirange_int: Value[Multirange[LocalTime]] = multirange(timestamp_int)  #519 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #519 (line in Coconut source)
#: tsmultirange_float :: Value (Multirange LocalTime)
tsmultirange_float: Value[Multirange[LocalTime]] = multirange(timestamp_float)  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #521 (line in Coconut source)
#: tstzmultirange_int :: Value (Multirange UTCTime)
tstzmultirange_int: Value[Multirange[UTCTime]] = multirange(timestamptz_int)  #523 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #523 (line in Coconut source)
#: tstzmultirange_float :: Value (Multirange UTCTime)
tstzmultirange_float: Value[Multirange[UTCTime]] = multirange(timestamptz_float)  #525 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #525 (line in Coconut source)
#: datemultirange :: Value (Multirange Day)
datemultirange: Value[Multirange[Day]] = multirange(date)  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #527 (line in Coconut source)


__all__ = [  #530 (line in Coconut source)
    "Array",  #531 (line in Coconut source)
    "array",  #532 (line in Coconut source)
    "bool",  #533 (line in Coconut source)
    "bytea_lazy",  #534 (line in Coconut source)
    "bytea_strict",  #535 (line in Coconut source)
    "char",  #536 (line in Coconut source)
    "composite",  #537 (line in Coconut source)
    "Composite",  #538 (line in Coconut source)
    "date",  #539 (line in Coconut source)
    "datemultirange",  #540 (line in Coconut source)
    "daterange",  #541 (line in Coconut source)
    "DecodingError",  #542 (line in Coconut source)
    "dimensionArray",  #543 (line in Coconut source)
    "enum",  #544 (line in Coconut source)
    "float4",  #545 (line in Coconut source)
    "float8",  #546 (line in Coconut source)
    "fn",  #547 (line in Coconut source)
    "hstore",  #548 (line in Coconut source)
    "inet",  #549 (line in Coconut source)
    "int4multirange",  #550 (line in Coconut source)
    "int4range",  #551 (line in Coconut source)
    "int8multirange",  #552 (line in Coconut source)
    "int8range",  #553 (line in Coconut source)
    "int_",  #554 (line in Coconut source)
    "interval_float",  #555 (line in Coconut source)
    "interval_int",  #556 (line in Coconut source)
    "json_ast",  #557 (line in Coconut source)
    "json_bytes",  #558 (line in Coconut source)
    "jsonb_ast",  #559 (line in Coconut source)
    "jsonb_bytes",  #560 (line in Coconut source)
    "macaddr",  #561 (line in Coconut source)
    "multirange",  #562 (line in Coconut source)
    "nullableValueArray",  #563 (line in Coconut source)
    "nullableValueComposite",  #564 (line in Coconut source)
    "numeric",  #565 (line in Coconut source)
    "nummultirange",  #566 (line in Coconut source)
    "numrange",  #567 (line in Coconut source)
    "range_",  #568 (line in Coconut source)
    "refine",  #569 (line in Coconut source)
    "text_lazy",  #570 (line in Coconut source)
    "text_strict",  #571 (line in Coconut source)
    "time_float",  #572 (line in Coconut source)
    "time_int",  #573 (line in Coconut source)
    "timestamp_float",  #574 (line in Coconut source)
    "timestamp_int",  #575 (line in Coconut source)
    "timestamptz_float",  #576 (line in Coconut source)
    "timestamptz_int",  #577 (line in Coconut source)
    "timetz_float",  #578 (line in Coconut source)
    "timetz_int",  #579 (line in Coconut source)
    "tsmultirange_float",  #580 (line in Coconut source)
    "tsmultirange_int",  #581 (line in Coconut source)
    "tsrange_float",  #582 (line in Coconut source)
    "tsrange_int",  #583 (line in Coconut source)
    "tstzmultirange_float",  #584 (line in Coconut source)
    "tstzmultirange_int",  #585 (line in Coconut source)
    "tstzrange_float",  #586 (line in Coconut source)
    "tstzrange_int",  #587 (line in Coconut source)
    "typedNullableValueComposite",  #588 (line in Coconut source)
    "typedValueComposite",  #589 (line in Coconut source)
    "uuid",  #590 (line in Coconut source)
    "Value",  #591 (line in Coconut source)
    "valueArray",  #592 (line in Coconut source)
    "valueComposite",  #593 (line in Coconut source)
    "valueParser"]  #594 (line in Coconut source)
