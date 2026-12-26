#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4fe0f02

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/UUID/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.UUID (the uuid package): universally unique identifiers.

    from prelude.Data.UUID.V4 import nextRandom

    uuid <- nextRandom()   # with >>>=, or await in a do block
    fromString("c2cc10e1-57d6-4b6f-9899-38d972112d8c")  # Just(...)

A UUID is shown (and read) as its text, orders by it, and is Random, Binary,
Hashable, and FromJSON/ToJSON (as itself or as a key). The other modules make
them: V1 from the time and the network address, V4 from random numbers, and V3
and V5 from a name. Data.UUID.Util has what's inside of one.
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



import re  #15 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Data.Hashable import hashUsing  #19 (line in Coconut source)


class UUID(_coconut.NamedTuple("UUID", [("number", 'int')])):  #22 (line in Coconut source)
    """
    data UUID
    -- 128 bits, as a number
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('number',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        number: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __show__(self) -> str:  #27 (line in Coconut source)
        return _coconut_tail_call_of(toString)(self)  #27 (line in Coconut source)


    def __repr__(self) -> str:  #29 (line in Coconut source)
        return f"<UUID {toString(self)}>"  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[UUID, str])]:  #32 (line in Coconut source)
        _coconut_where_text_0 = s.lstrip()  #34 (line in Coconut source)

        return [(uuid, _coconut_where_text_0[36:]) for uuid in fromString(_coconut_where_text_0[:36])]  #33 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __random__(g: T.Any) -> (_coconut.typing.Tuple[UUID, T.Any]):  #37 (line in Coconut source)
        """A version 4 UUID."""  #38 (line in Coconut source)
        from prelude.System.Random import genWord64  #39 (line in Coconut source)
        high, g2 = genWord64(g)  #40 (line in Coconut source)
        low, g3 = genWord64(g2)  #41 (line in Coconut source)
        return _versioned(4, high << 64 | low), g3  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __putBinary__(self) -> T.Any:  #44 (line in Coconut source)
        from prelude.Data.Binary.Put import putByteString  #45 (line in Coconut source)
        return _coconut_tail_call_of(putByteString)(toByteString(self))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __getBinary__() -> T.Any:  #49 (line in Coconut source)
        from prelude.Data.Binary.Get import getByteString  #50 (line in Coconut source)
        return _coconut_tail_call_of(getByteString(16).__fmap__)(_from_bytes)  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __toJSON__(self) -> T.Any:  #53 (line in Coconut source)
        from prelude.Data.Aeson import String  #54 (line in Coconut source)
        return _coconut_tail_call_of(String)(toString(self))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #57 (line in Coconut source)
        return _coconut_tail_call_of(toString)(self)  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __parseJSON__(v: T.Any) -> T.Any:  #60 (line in Coconut source)
        from prelude.Data.Aeson import withText  #61 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UUID", UUID.__parseJSONKey__, v)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either[str, UUID]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #65 (line in Coconut source)
            Left("Invalid UUID"), Right, fromString(text))  #66 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __hashWithSalt__(self, salt: int) -> int:  #69 (line in Coconut source)
        return _coconut_tail_call_of(hashUsing)(toByteString, salt, self)  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #69 (line in Coconut source)

def _versioned(version: int, number: int) -> UUID:  #72 (line in Coconut source)
    """A UUID with the bits of a number, other than those that say what kind it is."""  #73 (line in Coconut source)
    return UUID(number & ~(0xF000 << 64 | 0xC000 << 48) | version << 76 | 0x8000 << 48)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_versioned)  #72 (line in Coconut source)


def _from_bytes(bs: bytes) -> UUID:  #77 (line in Coconut source)
    return UUID(int.from_bytes(bs, "big"))  #77 (line in Coconut source)


#: nil :: UUID
#: -- the one that's all zeros
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_bytes)  #77 (line in Coconut source)


nil: UUID = UUID(0)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


def null(uuid: UUID) -> bool:  #85 (line in Coconut source)
    """
    null :: UUID -> Bool
    -- whether it's nil
    """  #89 (line in Coconut source)
    return uuid == nil  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #85 (line in Coconut source)


def toString(uuid: UUID) -> str:  #93 (line in Coconut source)
    """
    toString :: UUID -> String
    -- in lower case, with hyphens
    """  #97 (line in Coconut source)
    _coconut_where_digits_0 = f"{uuid.number:032x}"  #101 (line in Coconut source)


    return "-".join(  #98 (line in Coconut source)
        (_coconut_where_digits_0[:8], _coconut_where_digits_0[8:12], _coconut_where_digits_0[12:16], _coconut_where_digits_0[16:20], _coconut_where_digits_0[20:]))  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toString)  #93 (line in Coconut source)


_text = re.compile("-".join((f"[0-9a-fA-F]{{{n}}}" for n in (8, 4, 4, 4, 12))))  #104 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def fromString(s: str) -> Maybe[UUID]:  #107 (line in Coconut source)
    """
    fromString :: String -> Maybe UUID
    -- in upper or lower case; the hyphens are needed
    """  #111 (line in Coconut source)
    if _text.fullmatch(s):  #112 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UUID(int(s.replace("-", ""), 16)))  #112 (line in Coconut source)
    return nothing  #112 (line in Coconut source)


#: toText :: UUID -> Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromString)  #107 (line in Coconut source)


toText = toString  #116 (line in Coconut source)
#: fromText :: Text -> Maybe UUID
fromText = fromString  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def toASCIIBytes(uuid: UUID) -> bytes:  #121 (line in Coconut source)
    """
    toASCIIBytes :: UUID -> ByteString
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(toString(uuid).encode)()  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toASCIIBytes)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def fromASCIIBytes(bs: bytes) -> Maybe[UUID]:  #128 (line in Coconut source)
    """
    fromASCIIBytes :: ByteString -> Maybe UUID
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(fromString)(bs.decode("latin-1"))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromASCIIBytes)  #128 (line in Coconut source)


toLazyASCIIBytes = toASCIIBytes  #135 (line in Coconut source)
fromLazyASCIIBytes = fromASCIIBytes  #136 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def toByteString(uuid: UUID) -> bytes:  #139 (line in Coconut source)
    """
    toByteString :: UUID -> ByteString
    -- its 16 bytes
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(uuid.number.to_bytes)(16, "big")  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toByteString)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def fromByteString(bs: bytes) -> Maybe[UUID]:  #147 (line in Coconut source)
    """
    fromByteString :: ByteString -> Maybe UUID
    -- for 16 bytes
    """  #151 (line in Coconut source)
    if len(bs) == 16:  #152 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_from_bytes(bs))  #152 (line in Coconut source)
    return nothing  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromByteString)  #147 (line in Coconut source)


def toWords(uuid: UUID) -> (_coconut.typing.Tuple[int, int, int, int]):  #155 (line in Coconut source)
    """
    toWords :: UUID -> (Word32, Word32, Word32, Word32)
    """  #158 (line in Coconut source)
    return T.cast(T.Any, _parts(uuid, 4, 32))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWords)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def fromWords(w0: int, w1: int, w2: int, w3: int) -> UUID:  #162 (line in Coconut source)
    """
    fromWords :: Word32 -> Word32 -> Word32 -> Word32 -> UUID
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(32, (w0, w1, w2, w3))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWords)  #162 (line in Coconut source)


def toWords64(uuid: UUID) -> (_coconut.typing.Tuple[int, int]):  #169 (line in Coconut source)
    """
    toWords64 :: UUID -> (Word64, Word64)
    """  #172 (line in Coconut source)
    return T.cast(T.Any, _parts(uuid, 2, 64))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toWords64)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def fromWords64(w0: int, w1: int) -> UUID:  #176 (line in Coconut source)
    """
    fromWords64 :: Word64 -> Word64 -> UUID
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(64, (w0, w1))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWords64)  #176 (line in Coconut source)


def _parts(uuid: UUID, n: int, bits: int) -> T.Tuple[int, ...]:  #183 (line in Coconut source)
    return tuple((uuid.number >> bits * i & (1 << bits) - 1 for i in reversed(range(n))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #183 (line in Coconut source)


def _joined(bits: int, parts: _coconut.typing.Iterable[int]) -> UUID:  #187 (line in Coconut source)
    return UUID(  #188 (line in Coconut source)
        reduce(lambda number, part: number << bits | int(part) & (1 << bits) - 1, parts, 0))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #187 (line in Coconut source)


__all__ = [  #193 (line in Coconut source)
    "UUID",  #194 (line in Coconut source)
    "nil",  #195 (line in Coconut source)
    "null",  #196 (line in Coconut source)
    "toString",  #197 (line in Coconut source)
    "fromString",  #198 (line in Coconut source)
    "toText",  #199 (line in Coconut source)
    "fromText",  #200 (line in Coconut source)
    "toASCIIBytes",  #201 (line in Coconut source)
    "fromASCIIBytes",  #202 (line in Coconut source)
    "toLazyASCIIBytes",  #203 (line in Coconut source)
    "fromLazyASCIIBytes",  #204 (line in Coconut source)
    "toByteString",  #205 (line in Coconut source)
    "fromByteString",  #206 (line in Coconut source)
    "toWords",  #207 (line in Coconut source)
    "fromWords",  #208 (line in Coconut source)
    "toWords64",  #209 (line in Coconut source)
    "fromWords64"]  #210 (line in Coconut source)
