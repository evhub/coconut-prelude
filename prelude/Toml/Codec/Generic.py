#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfdd52933

# Compiled with Coconut version 3.4.0-post_dev28
# This file was compiled from ../../../prelude-source/Toml/Codec/Generic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Codec.Generic (the tomland package): codecs from data types' fields.

    data Server(host: str, port: int)
    data Config(title: str, server: Server, tags: list[str], motd: Maybe[str])

    decode(genericCodec(Config), text)
    encode(genericCodec(Config), config)

A field that's another data type is a table, and a list of them is an array of
tables; a union whose constructors don't have fields is their names. For another
way, define __hasCodec__ (a static method from a name to a codec), and
__hasItemCodec__ for what's in a list (either Left a BiMap for a Value, or Right
a codec for a table).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev28', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import noInstance  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.newtype import Wrapper  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #24 (line in Coconut source)
from prelude.Data.Monoid import All  #25 (line in Coconut source)
from prelude.Data.Monoid import Any  #25 (line in Coconut source)
from prelude.Data.Monoid import First  #25 (line in Coconut source)
from prelude.Data.Monoid import Last  #25 (line in Coconut source)
from prelude.Data.Monoid import Product  #25 (line in Coconut source)
from prelude.Data.Monoid import Sum  #25 (line in Coconut source)
from prelude.Data.Time import Day  #26 (line in Coconut source)
from prelude.Data.Time import LocalTime  #26 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #26 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #26 (line in Coconut source)
from prelude.Data.Word import Word64  #27 (line in Coconut source)
from prelude.Data.Word import Word8  #27 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #28 (line in Coconut source)
from prelude.Toml.Codec.BiMap import iso  #29 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Array  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Bool  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _ByteString  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _ByteStringArray  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Day  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Double  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _EnumBounded  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Integer  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _LocalTime  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Natural  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Text  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _TimeOfDay  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Word  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _Word8  #30 (line in Coconut source)
from prelude.Toml.Codec.BiMap.Conversion import _ZonedTime  #30 (line in Coconut source)
import prelude.Toml.Codec.Combinator as Codecs  #34 (line in Coconut source)
from prelude.Toml.Codec.Di import dimap  #35 (line in Coconut source)
from prelude.Toml.Codec.Di import dioptional  #35 (line in Coconut source)
from prelude.Toml.Codec.Types import Codec  #36 (line in Coconut source)
from prelude.Toml.Codec.Types import TomlState  #36 (line in Coconut source)
from prelude.Toml.Codec.Types import _read  #36 (line in Coconut source)
from prelude.Toml.Codec.Types import _written  #36 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #37 (line in Coconut source)
from prelude.Validation import Success  #38 (line in Coconut source)
from prelude.util import field_types  #39 (line in Coconut source)
from prelude.util import type_parts  #39 (line in Coconut source)


class TomlOptions(_coconut.typing.NamedTuple("TomlOptions", [("tomlOptionsFieldModifier", '_coconut.typing.Callable[[T.Any, str], str]')])):  #42 (line in Coconut source)
    """
    data TomlOptions a = TomlOptions {tomlOptionsFieldModifier :: Proxy a -> String -> String}
    -- the name in TOML for a field, given the type
    """  #46 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('tomlOptionsFieldModifier',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        tomlOptionsFieldModifier: _coconut.typing.Callable[[T.Any, str], str]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tomlOptionsFieldModifier,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tomlOptionsFieldModifier',))  #42 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def genericCodec(tp: T.Type[_coconut_typevar_A_0]) -> Codec[_coconut_typevar_A_0, _coconut_typevar_A_0]:  #49 (line in Coconut source)
    """
    genericCodec :: (Generic a, GenericCodec (Rep a)) => TomlCodec a
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(genericCodecWithOptions)(TomlOptions(lambda _, name: name), tp)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericCodec)  #49 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def genericCodecWithOptions(options: TomlOptions, tp: T.Type[_coconut_typevar_A_1]) -> Codec[_coconut_typevar_A_1, _coconut_typevar_A_1]:  #56 (line in Coconut source)
    """
    genericCodecWithOptions :: (Generic a, GenericCodec (Rep a), Typeable a) => TomlOptions a -> TomlCodec a
    """  #59 (line in Coconut source)
    origin, args = type_parts(tp)  #60 (line in Coconut source)
    if not (hasattr)(origin, "_fields"):  #61 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("a data type with one constructor", origin)  #62 (line in Coconut source)
    codecs = [  #63 (line in Coconut source)
        (name, hasCodec(field_type, Key((options.tomlOptionsFieldModifier(origin, name),))))  #64 (line in Coconut source)
        for name, field_type in field_types(origin, args).items()]  #65 (line in Coconut source)
    return _coconut_tail_call_of(Codec)(  #67 (line in Coconut source)
        lambda toml: asTypeOf(traverse(lambda item: _read(item[1], toml), codecs), Success([])).__fmap__(  #68 (line in Coconut source)
            lambda xs: origin(*xs)),  #69 (line in Coconut source)
        lambda x: TomlState(lambda toml: (  #71 (line in Coconut source)
            Just(x), reduce(lambda t, item: _written(item[1], getattr(x, item[0])).unTomlState(t)[1], codecs, toml))))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericCodecWithOptions)  #56 (line in Coconut source)


def stripTypeNamePrefix(tp: T.Any, name: str) -> str:  #77 (line in Coconut source)
    """
    stripTypeNamePrefix :: Typeable a => Proxy a -> String -> String
    -- userName as a field of a User is name; if it doesn't start with the
    --  name of the type, it's what's from the first capital on
    """  #82 (line in Coconut source)
    start = _lower(getattr(tp, "__name__", ""))  #83 (line in Coconut source)
    rest = name[len(start):] if start and name.startswith(start) else name.lstrip("abcdefghijklmnopqrstuvwxyz")  #84 (line in Coconut source)
    return _lower(rest.lstrip("_")) or name  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTypeNamePrefix)  #77 (line in Coconut source)


def _lower(name: str) -> str:  #88 (line in Coconut source)
    return name[:1].lower() + name[1:]  #88 (line in Coconut source)


#: stripTypeNameOptions :: Typeable a => TomlOptions a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower)  #88 (line in Coconut source)


stripTypeNameOptions = TomlOptions(stripTypeNamePrefix)  #92 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def stripTypeNameCodec(tp: T.Type[_coconut_typevar_A_2]) -> Codec[_coconut_typevar_A_2, _coconut_typevar_A_2]:  #95 (line in Coconut source)
    """
    stripTypeNameCodec :: (Generic a, GenericCodec (Rep a), Typeable a) => TomlCodec a
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(genericCodecWithOptions)(stripTypeNameOptions, tp)  #99 (line in Coconut source)


# Which way to write bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTypeNameCodec)  #95 (line in Coconut source)


class ByteStringAsText(_coconut.typing.NamedTuple("ByteStringAsText", [("unByteStringAsText", 'bytes')]), Wrapper):  #105 (line in Coconut source)
    """
    newtype ByteStringAsText = ByteStringAsText {unByteStringAsText :: ByteString}
    """  #108 (line in Coconut source)


    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('unByteStringAsText',)  #105 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        unByteStringAsText: bytes  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unByteStringAsText,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unByteStringAsText',))  #105 (line in Coconut source)

class ByteStringAsBytes(_coconut.typing.NamedTuple("ByteStringAsBytes", [("unByteStringAsBytes", 'bytes')]), Wrapper):  #111 (line in Coconut source)
    """
    newtype ByteStringAsBytes = ByteStringAsBytes {unByteStringAsBytes :: ByteString}
    -- as an array of numbers
    """  #115 (line in Coconut source)


# Codecs by type:


    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('unByteStringAsBytes',)  #111 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        unByteStringAsBytes: bytes  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unByteStringAsBytes,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unByteStringAsBytes',))  #111 (line in Coconut source)

_value_types = {  #121 (line in Coconut source)
    bool: _Bool,  #122 (line in Coconut source)
    int: _Integer,  #123 (line in Coconut source)
    float: _Double,  #124 (line in Coconut source)
    str: _Text,  #125 (line in Coconut source)
    Natural: _Natural,  #126 (line in Coconut source)
    Word64: _Word,  #127 (line in Coconut source)
    Word8: _Word8,  #128 (line in Coconut source)
    ZonedTime: _ZonedTime,  #129 (line in Coconut source)
    LocalTime: _LocalTime,  #130 (line in Coconut source)
    Day: _Day,  #131 (line in Coconut source)
    TimeOfDay: _TimeOfDay,  #132 (line in Coconut source)
    ByteStringAsText: iso(((lambda _coconut_obj: _coconut_obj.unByteStringAsText) if TYPE_CHECKING else _coconut.operator.attrgetter("unByteStringAsText")), ByteStringAsText).__andThen__(_ByteString),  #133 (line in Coconut source)
    ByteStringAsBytes: iso(((lambda _coconut_obj: _coconut_obj.unByteStringAsBytes) if TYPE_CHECKING else _coconut.operator.attrgetter("unByteStringAsBytes")), ByteStringAsBytes).__andThen__(_ByteStringArray)}  #134 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def hasItemCodec(tp: T.Any) -> Either[T.Any, Codec[T.Any, T.Any]]:  #138 (line in Coconut source)
    """
    hasItemCodec :: HasItemCodec a => Either (TomlBiMap a AnyValue) (TomlCodec a)
    -- for what's in a list: a Value, or a table
    """  #142 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #144 (line in Coconut source)


    return _coconut_tail_call_of(_item)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasItemCodec)  #138 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _item(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Either[T.Any, Codec[T.Any, T.Any]]:  #147 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Either[T.Any, Codec[T.Any, T.Any]]'})  #148 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #147 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #149 (line in Coconut source)
                origin = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #149 (line in Coconut source)
                if (defines)(origin, "__hasItemCodec__"):  #149 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__hasItemCodec__"))()  #149 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_0 = False  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #150 (line in Coconut source)
                origin = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #150 (line in Coconut source)
                if origin in _value_types:  #150 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_value_types[origin])  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_0 = False  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #151 (line in Coconut source)
                args = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                if _coconut_match_args[0] == list:  #151 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                args = _coconut_match_set_name_args  #151 (line in Coconut source)

                return _coconut_tail_call_of(either)(  #152 (line in Coconut source)
                    lambda b: Left(_Array(b)),  #153 (line in Coconut source)
                    lambda _: noInstance("HasItemCodec (since TOML doesn't have arrays of arrays of tables)", list),  #154 (line in Coconut source)
                    hasItemCodec(args[0] if args else T.Any))  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #157 (line in Coconut source)
                origin = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #157 (line in Coconut source)
                if _is_enumeration(origin):  #157 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_EnumBounded(origin))  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    _coconut_match_check_0 = False  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #158 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #158 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #158 (line in Coconut source)
                origin = _coconut_sentinel  #158 (line in Coconut source)
                args = _coconut_sentinel  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #158 (line in Coconut source)
                args = _coconut_match_set_name_args  #158 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #158 (line in Coconut source)

                    _coconut_case_match_to_0 = hasItemCodec(next(iter(field_types(origin, args).values())))  #159 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
                    if TYPE_CHECKING:  #160 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #160 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #160 (line in Coconut source)
                        b = _coconut_sentinel  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #160 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut.matched_fields  #160 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_0[0]  #160 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
                    if _coconut_case_match_check_0:  #160 (line in Coconut source)
                        b = _coconut_match_set_name_b  #160 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(iso(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), origin).__andThen__(b))  #160 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
                        if TYPE_CHECKING:  #161 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_sentinel  #161 (line in Coconut source)
                            codec = _coconut_sentinel  #161 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #161 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut.matched_fields  #161 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #161 (line in Coconut source)
                                _coconut_match_set_name_codec = _coconut_match_temp_1[0]  #161 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #161 (line in Coconut source)
                        if _coconut_case_match_check_0:  #161 (line in Coconut source)
                            codec = _coconut_match_set_name_codec  #161 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
                            return _coconut_tail_call_of(Right)(dimap(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), origin, codec))  #161 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
                        if TYPE_CHECKING:  #159 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #159 (line in Coconut source)
                                _coconut.match_already_handled()  #159 (line in Coconut source)
                            else:  #159 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #159 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #159 (line in Coconut source)

                    raise _coconut_MatchError('match hasItemCodec(next(iter(field_types(origin, args).values()))):', _coconut_case_match_to_0)  #159 (line in Coconut source)

                else:  #158 (line in Coconut source)
                    _coconut_match_check_0 = False  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #162 (line in Coconut source)
                origin = _coconut_sentinel  #162 (line in Coconut source)
                tp = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #162 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #162 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #162 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #162 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(genericCodec(tp))  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_0 = False  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
            if _coconut_match_args_len == 3:  #163 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)

                raise TypeError("use ByteStringAsText or ByteStringAsBytes to say how to write bytes in TOML")  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #165 (line in Coconut source)
                tp = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #165 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #165 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasItemCodec", tp)  #165 (line in Coconut source)



        if _coconut_match_check_0 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item:', _coconut_match_args)  #147 (line in Coconut source)




def _is_enumeration(origin: T.Any) -> bool:  #168 (line in Coconut source)
    _coconut_where_variants_0 = getattr(origin, "__union_variants__", ())  #170 (line in Coconut source)


    return bool(_coconut_where_variants_0) and all((not variant._fields for variant in _coconut_where_variants_0))  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #168 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def hasCodec(tp: T.Any, name: _coconut.typing.Union[str, Key]) -> Codec[T.Any, T.Any]:  #173 (line in Coconut source)
    """
    hasCodec :: HasCodec a => Key -> TomlCodec a
    """  #176 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #178 (line in Coconut source)


#: The codecs for a collection of what's in a list: of values, and of tables.
    return _coconut_tail_call_of(_codec)(_coconut_where_origin_1, _coconut_where_args_1, tp, name)  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasCodec)  #173 (line in Coconut source)


_collections = {  #182 (line in Coconut source)
    list: (Codecs.arrayOf, Codecs.list),  #183 (line in Coconut source)
    NonEmpty: (Codecs.arrayNonEmptyOf, Codecs.nonEmpty),  #184 (line in Coconut source)
    frozenset: (Codecs.arraySetOf, Codecs.set)}  #185 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _codec(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, name: _coconut.typing.Union[str, Key]) -> Codec[T.Any, T.Any]:  #189 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, name', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "name": '_coconut.typing.Union[str, Key]', "return": 'Codec[T.Any, T.Any]'})  #190 (line in Coconut source)
    def _codec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        if TYPE_CHECKING:  #189 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #189 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #189 (line in Coconut source)
        if not _coconut_match_check_1:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #191 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #191 (line in Coconut source)
                origin = _coconut_sentinel  #191 (line in Coconut source)
                name = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #191 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_4  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_1 = True  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #191 (line in Coconut source)
                name = _coconut_match_set_name_name  #191 (line in Coconut source)
                if (defines)(origin, "__hasCodec__"):  #191 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__hasCodec__"))(name)  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_1 = False  #191 (line in Coconut source)

        if not _coconut_match_check_1:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #192 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #192 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #192 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #192 (line in Coconut source)
                origin = _coconut_sentinel  #192 (line in Coconut source)
                args = _coconut_sentinel  #192 (line in Coconut source)
                name = _coconut_sentinel  #192 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #192 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_5  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_1 = True  #192 (line in Coconut source)
            if _coconut_match_check_1:  #192 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #192 (line in Coconut source)
                args = _coconut_match_set_name_args  #192 (line in Coconut source)
                name = _coconut_match_set_name_name  #192 (line in Coconut source)
                if origin in (Maybe, Just):  #192 (line in Coconut source)

                    return _coconut_tail_call_of(dioptional)(hasCodec(args[0] if args else T.Any, name))  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_1 = False  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #193 (line in Coconut source)
                args = _coconut_sentinel  #193 (line in Coconut source)
                name = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #193 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #193 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #193 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_6  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                args = _coconut_match_set_name_args  #193 (line in Coconut source)
                name = _coconut_match_set_name_name  #193 (line in Coconut source)
                if type(None) in args:  #193 (line in Coconut source)

                    _coconut_where_inner_0 = T.Union[tuple((arg for arg in args if arg is not type(None)))]  #197 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(  #194 (line in Coconut source)
                        lambda x: nothing if x is None else Just(x), _coconut_partial(maybe, None, ident), dioptional(hasCodec(_coconut_where_inner_0, name)))  #195 (line in Coconut source)

                else:  #193 (line in Coconut source)
                    _coconut_match_check_1 = False  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #198 (line in Coconut source)
                origin = _coconut_sentinel  #198 (line in Coconut source)
                args = _coconut_sentinel  #198 (line in Coconut source)
                name = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #198 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #198 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_7  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #198 (line in Coconut source)
                args = _coconut_match_set_name_args  #198 (line in Coconut source)
                name = _coconut_match_set_name_name  #198 (line in Coconut source)
                if origin in _collections:  #198 (line in Coconut source)

                    of_values, of_tables = _collections[origin]  #199 (line in Coconut source)
                    _coconut_case_match_to_1 = hasItemCodec(args[0] if args else T.Any)  #200 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
                    if TYPE_CHECKING:  #201 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #201 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #201 (line in Coconut source)
                        b = _coconut_sentinel  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #201 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut.matched_fields  #201 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #201 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8[0]  #201 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #201 (line in Coconut source)
                    if _coconut_case_match_check_1:  #201 (line in Coconut source)
                        b = _coconut_match_set_name_b  #201 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
                        return _coconut_tail_call_of(of_values)(b, name)  #202 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #203 (line in Coconut source)
                        if TYPE_CHECKING:  #203 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #203 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_sentinel  #203 (line in Coconut source)
                            codec = _coconut_sentinel  #203 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #203 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut.matched_fields  #203 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #203 (line in Coconut source)
                                _coconut_match_set_name_codec = _coconut_match_temp_9[0]  #203 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #203 (line in Coconut source)
                        if _coconut_case_match_check_1:  #203 (line in Coconut source)
                            codec = _coconut_match_set_name_codec  #203 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #203 (line in Coconut source)
                            return _coconut_tail_call_of(of_tables)(codec, name)  #204 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
                        if TYPE_CHECKING:  #200 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #200 (line in Coconut source)
                                _coconut.match_already_handled()  #200 (line in Coconut source)
                            else:  #200 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_1)  #200 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #200 (line in Coconut source)

                else:  #198 (line in Coconut source)
                    _coconut_match_check_1 = False  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #205 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #205 (line in Coconut source)
                origin = _coconut_sentinel  #205 (line in Coconut source)
                args = _coconut_sentinel  #205 (line in Coconut source)
                name = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #205 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #205 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_10  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #205 (line in Coconut source)
                args = _coconut_match_set_name_args  #205 (line in Coconut source)
                name = _coconut_match_set_name_name  #205 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, T.Mapping):  #205 (line in Coconut source)

                    _coconut_where_key_type_0, _coconut_where_val_type_0 = args or (str, T.Any)  #207 (line in Coconut source)
                    return _coconut_tail_call_of(Codecs.map)(hasCodec(_coconut_where_key_type_0, "key"), hasCodec(_coconut_where_val_type_0, "val"), name)  #206 (line in Coconut source)

                else:  #205 (line in Coconut source)
                    _coconut_match_check_1 = False  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #208 (line in Coconut source)
                name = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                if _coconut_match_args[0] == All:  #208 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #208 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_11  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                name = _coconut_match_set_name_name  #208 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.all)(name)  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #209 (line in Coconut source)
                name = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                if _coconut_match_args[0] == Any:  #209 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #209 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_12  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.any)(name)  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #210 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #210 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #210 (line in Coconut source)
                args = _coconut_sentinel  #210 (line in Coconut source)
                name = _coconut_sentinel  #210 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                if _coconut_match_args[0] == Sum:  #210 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #210 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #210 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                args = _coconut_match_set_name_args  #210 (line in Coconut source)
                name = _coconut_match_set_name_name  #210 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.sum)(_coconut_partial(hasCodec, args[0]), name)  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #211 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #211 (line in Coconut source)
                args = _coconut_sentinel  #211 (line in Coconut source)
                name = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                if _coconut_match_args[0] == Product:  #211 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #211 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #211 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_14  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                args = _coconut_match_set_name_args  #211 (line in Coconut source)
                name = _coconut_match_set_name_name  #211 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.product)(_coconut_partial(hasCodec, args[0]), name)  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #212 (line in Coconut source)
                args = _coconut_sentinel  #212 (line in Coconut source)
                name = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                if _coconut_match_args[0] == First:  #212 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #212 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #212 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                args = _coconut_match_set_name_args  #212 (line in Coconut source)
                name = _coconut_match_set_name_name  #212 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.first)(_coconut_partial(hasCodec, args[0]), name)  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
                args = _coconut_sentinel  #213 (line in Coconut source)
                name = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                if _coconut_match_args[0] == Last:  #213 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #213 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #213 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_16  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                args = _coconut_match_set_name_args  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.last)(_coconut_partial(hasCodec, args[0]), name)  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #214 (line in Coconut source)
                tp = _coconut_sentinel  #214 (line in Coconut source)
                name = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #214 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #214 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_17  #214 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_18  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #214 (line in Coconut source)
                name = _coconut_match_set_name_name  #214 (line in Coconut source)

                _coconut_case_match_to_2 = hasItemCodec(tp)  #215 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #216 (line in Coconut source)
                if TYPE_CHECKING:  #216 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #216 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #216 (line in Coconut source)
                    b = _coconut_sentinel  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Left):  #216 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut.matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_19[0]  #216 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #216 (line in Coconut source)
                if _coconut_case_match_check_2:  #216 (line in Coconut source)
                    b = _coconut_match_set_name_b  #216 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #216 (line in Coconut source)
                    return _coconut_tail_call_of(Codecs.match_)(b, name)  #216 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #217 (line in Coconut source)
                    if TYPE_CHECKING:  #217 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #217 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_sentinel  #217 (line in Coconut source)
                        codec = _coconut_sentinel  #217 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #217 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut.matched_fields  #217 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #217 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_match_temp_20[0]  #217 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #217 (line in Coconut source)
                    if _coconut_case_match_check_2:  #217 (line in Coconut source)
                        codec = _coconut_match_set_name_codec  #217 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #217 (line in Coconut source)
                        return _coconut_tail_call_of(Codecs.table)(codec, name)  #217 (line in Coconut source)


                if _coconut_case_match_check_2 is False:  #215 (line in Coconut source)
                    if TYPE_CHECKING:  #215 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #215 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #215 (line in Coconut source)
                            _coconut.match_already_handled()  #215 (line in Coconut source)
                        else:  #215 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #215 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #215 (line in Coconut source)

                raise _coconut_MatchError('match hasItemCodec(tp):', _coconut_case_match_to_2)  #215 (line in Coconut source)


        if _coconut_match_check_1 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _codec:', _coconut_match_args)  #189 (line in Coconut source)




__all__ = [  #220 (line in Coconut source)
    "TomlOptions",  #221 (line in Coconut source)
    "genericCodec",  #222 (line in Coconut source)
    "genericCodecWithOptions",  #223 (line in Coconut source)
    "stripTypeNamePrefix",  #224 (line in Coconut source)
    "stripTypeNameOptions",  #225 (line in Coconut source)
    "stripTypeNameCodec",  #226 (line in Coconut source)
    "ByteStringAsText",  #227 (line in Coconut source)
    "ByteStringAsBytes",  #228 (line in Coconut source)
    "hasItemCodec",  #229 (line in Coconut source)
    "hasCodec"]  #230 (line in Coconut source)
