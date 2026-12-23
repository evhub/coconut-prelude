#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa8483199

# Compiled with Coconut version 3.4.0-post_dev36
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.typevars import TypeForm  #39 (line in Coconut source)
from prelude.util import field_types  #40 (line in Coconut source)
from prelude.util import type_parts  #40 (line in Coconut source)


class TomlOptions(_coconut.typing.NamedTuple("TomlOptions", [("tomlOptionsFieldModifier", '_coconut.typing.Callable[[T.Any, str], str]')])):  #43 (line in Coconut source)
    """
    data TomlOptions a = TomlOptions {tomlOptionsFieldModifier :: Proxy a -> String -> String}
    -- the name in TOML for a field, given the type
    """  #47 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('tomlOptionsFieldModifier',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        tomlOptionsFieldModifier: _coconut.typing.Callable[[T.Any, str], str]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tomlOptionsFieldModifier,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tomlOptionsFieldModifier',))  #43 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def genericCodec(tp: T.Type[_coconut_typevar_A_0]) -> Codec[_coconut_typevar_A_0, _coconut_typevar_A_0]:  #50 (line in Coconut source)
    """
    genericCodec :: (Generic a, GenericCodec (Rep a)) => TomlCodec a
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(genericCodecWithOptions)(TomlOptions(lambda _, name: name), tp)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericCodec)  #50 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def genericCodecWithOptions(options: TomlOptions, tp: T.Type[_coconut_typevar_A_1]) -> Codec[_coconut_typevar_A_1, _coconut_typevar_A_1]:  #57 (line in Coconut source)
    """
    genericCodecWithOptions :: (Generic a, GenericCodec (Rep a), Typeable a) => TomlOptions a -> TomlCodec a
    """  #60 (line in Coconut source)
    origin, args = type_parts(tp)  #61 (line in Coconut source)
    if not (hasattr)(origin, "_fields"):  #62 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("a data type with one constructor", origin)  #63 (line in Coconut source)
    codecs = [  #64 (line in Coconut source)
        (name, hasCodec(field_type, Key((options.tomlOptionsFieldModifier(origin, name),))))  #65 (line in Coconut source)
        for name, field_type in field_types(origin, args).items()]  #66 (line in Coconut source)
    return _coconut_tail_call_of(Codec)(  #68 (line in Coconut source)
        lambda toml: asTypeOf(traverse(lambda item: _read(item[1], toml), codecs), Success([])).__fmap__(  #69 (line in Coconut source)
            lambda xs: origin(*xs)),  #70 (line in Coconut source)
        lambda x: TomlState(lambda toml: (  #72 (line in Coconut source)
            Just(x), reduce(lambda t, item: _written(item[1], getattr(x, item[0])).unTomlState(t)[1], codecs, toml))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericCodecWithOptions)  #57 (line in Coconut source)


def stripTypeNamePrefix(tp: T.Any, name: str) -> str:  #78 (line in Coconut source)
    """
    stripTypeNamePrefix :: Typeable a => Proxy a -> String -> String
    -- userName as a field of a User is name; if it doesn't start with the
    --  name of the type, it's what's from the first capital on
    """  #83 (line in Coconut source)
    start = _lower(getattr(tp, "__name__", ""))  #84 (line in Coconut source)
    rest = name[len(start):] if start and name.startswith(start) else name.lstrip("abcdefghijklmnopqrstuvwxyz")  #85 (line in Coconut source)
    return _lower(rest.lstrip("_")) or name  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTypeNamePrefix)  #78 (line in Coconut source)


def _lower(name: str) -> str:  #89 (line in Coconut source)
    return name[:1].lower() + name[1:]  #89 (line in Coconut source)


#: stripTypeNameOptions :: Typeable a => TomlOptions a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower)  #89 (line in Coconut source)


stripTypeNameOptions = TomlOptions(stripTypeNamePrefix)  #93 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def stripTypeNameCodec(tp: T.Type[_coconut_typevar_A_2]) -> Codec[_coconut_typevar_A_2, _coconut_typevar_A_2]:  #96 (line in Coconut source)
    """
    stripTypeNameCodec :: (Generic a, GenericCodec (Rep a), Typeable a) => TomlCodec a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(genericCodecWithOptions)(stripTypeNameOptions, tp)  #100 (line in Coconut source)


# Which way to write bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTypeNameCodec)  #96 (line in Coconut source)


class ByteStringAsText(_coconut.typing.NamedTuple("ByteStringAsText", [("unByteStringAsText", 'bytes')]), Wrapper):  #106 (line in Coconut source)
    """
    newtype ByteStringAsText = ByteStringAsText {unByteStringAsText :: ByteString}
    """  #109 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('unByteStringAsText',)  #106 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        unByteStringAsText: bytes  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unByteStringAsText,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unByteStringAsText',))  #106 (line in Coconut source)

class ByteStringAsBytes(_coconut.typing.NamedTuple("ByteStringAsBytes", [("unByteStringAsBytes", 'bytes')]), Wrapper):  #112 (line in Coconut source)
    """
    newtype ByteStringAsBytes = ByteStringAsBytes {unByteStringAsBytes :: ByteString}
    -- as an array of numbers
    """  #116 (line in Coconut source)


# Codecs by type:


    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('unByteStringAsBytes',)  #112 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        unByteStringAsBytes: bytes  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unByteStringAsBytes,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unByteStringAsBytes',))  #112 (line in Coconut source)

_value_types = {  #122 (line in Coconut source)
    bool: _Bool,  #123 (line in Coconut source)
    int: _Integer,  #124 (line in Coconut source)
    float: _Double,  #125 (line in Coconut source)
    str: _Text,  #126 (line in Coconut source)
    Natural: _Natural,  #127 (line in Coconut source)
    Word64: _Word,  #128 (line in Coconut source)
    Word8: _Word8,  #129 (line in Coconut source)
    ZonedTime: _ZonedTime,  #130 (line in Coconut source)
    LocalTime: _LocalTime,  #131 (line in Coconut source)
    Day: _Day,  #132 (line in Coconut source)
    TimeOfDay: _TimeOfDay,  #133 (line in Coconut source)
    ByteStringAsText: iso(((lambda _coconut_obj: _coconut_obj.unByteStringAsText) if TYPE_CHECKING else _coconut.operator.attrgetter("unByteStringAsText")), ByteStringAsText).__andThen__(_ByteString),  #134 (line in Coconut source)
    ByteStringAsBytes: iso(((lambda _coconut_obj: _coconut_obj.unByteStringAsBytes) if TYPE_CHECKING else _coconut.operator.attrgetter("unByteStringAsBytes")), ByteStringAsBytes).__andThen__(_ByteStringArray)}  #135 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def hasItemCodec(tp: T.Any) -> Either[T.Any, Codec[T.Any, T.Any]]:  #139 (line in Coconut source)
    """
    hasItemCodec :: HasItemCodec a => Either (TomlBiMap a AnyValue) (TomlCodec a)
    -- for what's in a list: a Value, or a table
    """  #143 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #145 (line in Coconut source)


    return _coconut_tail_call_of(_item)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasItemCodec)  #139 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _item(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Either[T.Any, Codec[T.Any, T.Any]]:  #148 (line in Coconut source)

        _coconut_case_origin_0 = origin  #150 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__hasItemCodec__"):  #150 (line in Coconut source)
            return method(_coconut_case_origin_0, "__hasItemCodec__")()  #150 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #151 (line in Coconut source)
        if _coconut_case_origin_1 in _value_types:  #151 (line in Coconut source)
            return Left(_value_types[_coconut_case_origin_1])  #151 (line in Coconut source)
        _coconut_case_item_0 = origin  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            return either(  #153 (line in Coconut source)
                lambda b: Left(_Array(b)),  #154 (line in Coconut source)
                lambda _: noInstance("HasItemCodec (since TOML doesn't have arrays of arrays of tables)", list),  #155 (line in Coconut source)
                hasItemCodec(args[0] if args else T.Any))  #156 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #158 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_2):  #158 (line in Coconut source)
            return Left(_EnumBounded(_coconut_case_origin_2))  #158 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #159 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_3, type) and (issubclass)(_coconut_case_origin_3, Wrapper):  #159 (line in Coconut source)
            _coconut_case_match_to_0 = hasItemCodec(next(iter(field_types(_coconut_case_origin_3, args).values())))  #160 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #161 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_case_b_0 = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left):  #161 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #161 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0[0]  #161 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_0:  #161 (line in Coconut source)
                _coconut_case_b_0 = _coconut_match_set_name_b  #161 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
                return Left(iso(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), _coconut_case_origin_3).__andThen__(_coconut_case_b_0))  #161 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                    _coconut_match_set_name_codec = _coconut_sentinel  #162 (line in Coconut source)
                    codec = _coconut_sentinel  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Right):  #162 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_1[0]  #162 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #162 (line in Coconut source)
                if _coconut_case_match_check_0:  #162 (line in Coconut source)
                    codec = _coconut_match_set_name_codec  #162 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                    return Right(dimap(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), _coconut_case_origin_3, codec))  #162 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #160 (line in Coconut source)
                        _coconut.match_already_handled()  #160 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #160 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #160 (line in Coconut source)

            raise _coconut_MatchError('match hasItemCodec(next(iter(field_types(origin, args).values()))):', _coconut_case_match_to_0)  #160 (line in Coconut source)

        _coconut_case_origin_4 = _coconut_sentinel  #163 (line in Coconut source)
        _coconut_case_tp_0 = tp  #163 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_4, "_fields"):  #163 (line in Coconut source)
            return Right(genericCodec(_coconut_case_tp_0))  #163 (line in Coconut source)
        _coconut_case_item_1 = origin  #164 (line in Coconut source)
        if _coconut.bool():  #164 (line in Coconut source)
            raise TypeError("use ByteStringAsText or ByteStringAsBytes to say how to write bytes in TOML")  #165 (line in Coconut source)
        return noInstance("HasItemCodec", tp)  #166 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Either[T.Any, Codec[T.Any, T.Any]]'})  #149 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #150 (line in Coconut source)
                if (defines)(origin, "__hasItemCodec__"):  #150 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__hasItemCodec__"))()  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_0 = False  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #151 (line in Coconut source)
                if origin in _value_types:  #151 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_value_types[origin])  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_0 = False  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                if _coconut_match_args[0] == list:  #152 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                args = _coconut_match_set_name_args  #152 (line in Coconut source)

                return _coconut_tail_call_of(either)(  #153 (line in Coconut source)
                    lambda b: Left(_Array(b)),  #154 (line in Coconut source)
                    lambda _: noInstance("HasItemCodec (since TOML doesn't have arrays of arrays of tables)", list),  #155 (line in Coconut source)
                    hasItemCodec(args[0] if args else T.Any))  #156 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #158 (line in Coconut source)
                if _is_enumeration(origin):  #158 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_EnumBounded(origin))  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_0 = False  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #159 (line in Coconut source)
                args = _coconut_match_set_name_args  #159 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #159 (line in Coconut source)

                    _coconut_case_match_to_0 = hasItemCodec(next(iter(field_types(origin, args).values())))  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #161 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #161 (line in Coconut source)
                        b = _coconut_sentinel  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #161 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #161 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_0[0]  #161 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #161 (line in Coconut source)
                    if _coconut_case_match_check_0:  #161 (line in Coconut source)
                        b = _coconut_match_set_name_b  #161 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(iso(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), origin).__andThen__(b))  #161 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
                        if TYPE_CHECKING:  #162 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_sentinel  #162 (line in Coconut source)
                            codec = _coconut_sentinel  #162 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #162 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #162 (line in Coconut source)
                                _coconut_match_set_name_codec = _coconut_match_temp_1[0]  #162 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #162 (line in Coconut source)
                        if _coconut_case_match_check_0:  #162 (line in Coconut source)
                            codec = _coconut_match_set_name_codec  #162 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
                            return _coconut_tail_call_of(Right)(dimap(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), origin, codec))  #162 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
                        if TYPE_CHECKING:  #160 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #160 (line in Coconut source)
                                _coconut.match_already_handled()  #160 (line in Coconut source)
                            else:  #160 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #160 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #160 (line in Coconut source)

                    raise _coconut_MatchError('match hasItemCodec(next(iter(field_types(origin, args).values()))):', _coconut_case_match_to_0)  #160 (line in Coconut source)

                else:  #159 (line in Coconut source)
                    _coconut_match_check_0 = False  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #163 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #163 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #163 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #163 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(genericCodec(tp))  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_0 = False  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 3:  #164 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)

                raise TypeError("use ByteStringAsText or ByteStringAsBytes to say how to write bytes in TOML")  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #166 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #166 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasItemCodec", tp)  #166 (line in Coconut source)



        if _coconut_match_check_0 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




def _is_enumeration(origin: T.Any) -> bool:  #169 (line in Coconut source)
    _coconut_where_variants_0 = getattr(origin, "__union_variants__", ())  #171 (line in Coconut source)


    return bool(_coconut_where_variants_0) and all((not variant._fields for variant in _coconut_where_variants_0))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #169 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def hasCodec(tp: TypeForm[_coconut_typevar_A_3], name: _coconut.typing.Union[str, Key]) -> Codec[T.Any, _coconut_typevar_A_3]:  #174 (line in Coconut source)
    """
    hasCodec :: HasCodec a => Key -> TomlCodec a
    """  #177 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #179 (line in Coconut source)


#: The codecs for a collection of what's in a list: of values, and of tables.
    return _coconut_tail_call_of(_codec)(_coconut_where_origin_1, _coconut_where_args_1, tp, name)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasCodec)  #174 (line in Coconut source)


_collections = {  #183 (line in Coconut source)
    list: (Codecs.arrayOf, Codecs.list),  #184 (line in Coconut source)
    NonEmpty: (Codecs.arrayNonEmptyOf, Codecs.nonEmpty),  #185 (line in Coconut source)
    frozenset: (Codecs.arraySetOf, Codecs.set)}  #186 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _codec(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, name: _coconut.typing.Union[str, Key]) -> Codec[T.Any, T.Any]:  #190 (line in Coconut source)

        _coconut_case_origin_5 = origin  #192 (line in Coconut source)
        if (defines)(_coconut_case_origin_5, "__hasCodec__"):  #192 (line in Coconut source)
            return method(_coconut_case_origin_5, "__hasCodec__")(name)  #192 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #193 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just):  #193 (line in Coconut source)
            return dioptional(hasCodec(args[0] if args else T.Any, name))  #193 (line in Coconut source)
        _coconut_case_item_2 = origin  #194 (line in Coconut source)
        if _coconut.bool():  #194 (line in Coconut source)
            if type(None) in args:  #194 (line in Coconut source)
                _coconut_where_inner_0 = T.Union[tuple((arg for arg in args if arg is not type(None)))]  #198 (line in Coconut source)
                return dimap(lambda x: nothing if x is None else Just(x), _coconut_partial(maybe, None, ident), dioptional(hasCodec(_coconut_where_inner_0, name)))  # type: ignore  #195 (line in Coconut source)

        _coconut_case_origin_7 = _coconut_case_args_0 = _coconut_sentinel  #199 (line in Coconut source)
        if _coconut_case_origin_7 in _collections:  #199 (line in Coconut source)
            of_values, of_tables = _collections[_coconut_case_origin_7]  #200 (line in Coconut source)
            _coconut_case_match_to_1 = hasItemCodec(_coconut_case_args_0[0] if _coconut_case_args_0 else T.Any)  #201 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #202 (line in Coconut source)
                _coconut_case__coconut_match_set_name_b_0 = _coconut_sentinel  #202 (line in Coconut source)
                _coconut_case_b_1 = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left):  #202 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #202 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_b_0 = _coconut_match_temp_4[0]  #202 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_1:  #202 (line in Coconut source)
                _coconut_case_b_1 = _coconut_case__coconut_match_set_name_b_0  #202 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
                return of_values(_coconut_case_b_1, name)  #203 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #204 (line in Coconut source)
                if TYPE_CHECKING:  #204 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #204 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_codec_0 = _coconut_sentinel  #204 (line in Coconut source)
                    _coconut_case_codec_0 = _coconut_sentinel  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right):  #204 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #204 (line in Coconut source)
                        _coconut_case__coconut_match_set_name_codec_0 = _coconut_match_temp_5[0]  #204 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #204 (line in Coconut source)
                if _coconut_case_match_check_1:  #204 (line in Coconut source)
                    _coconut_case_codec_0 = _coconut_case__coconut_match_set_name_codec_0  #204 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #204 (line in Coconut source)
                    return of_tables(_coconut_case_codec_0, name)  #205 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #201 (line in Coconut source)
                if TYPE_CHECKING:  #201 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #201 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #201 (line in Coconut source)
                        _coconut.match_already_handled()  #201 (line in Coconut source)
                    else:  #201 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #201 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #201 (line in Coconut source)

            return None  #199 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #206 (line in Coconut source)
        if (isinstance)(_coconut_case_origin_8, type) and (issubclass)(_coconut_case_origin_8, T.Mapping):  #206 (line in Coconut source)
            _coconut_where_key_type_0, _coconut_where_val_type_0 = _coconut_case_args_1 or (str, T.Any)  #208 (line in Coconut source)
            return Codecs.map(hasCodec(_coconut_where_key_type_0, "key"), hasCodec(_coconut_where_val_type_0, "val"), name)  #207 (line in Coconut source)

        _coconut_case_item_3 = origin  #209 (line in Coconut source)
        if _coconut.bool():  #209 (line in Coconut source)
            return Codecs.all(name)  #209 (line in Coconut source)
        _coconut_case_item_4 = origin  #210 (line in Coconut source)
        if _coconut.bool():  #210 (line in Coconut source)
            return Codecs.any(name)  #210 (line in Coconut source)
        _coconut_case_item_5 = origin  #211 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            return Codecs.sum(_coconut_partial(hasCodec, args[0]), name)  #211 (line in Coconut source)
        _coconut_case_item_6 = origin  #212 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            return Codecs.product(_coconut_partial(hasCodec, args[0]), name)  #212 (line in Coconut source)
        _coconut_case_item_7 = origin  #213 (line in Coconut source)
        if _coconut.bool():  #213 (line in Coconut source)
            return Codecs.first(_coconut_partial(hasCodec, args[0]), name)  #213 (line in Coconut source)
        _coconut_case_item_8 = origin  #214 (line in Coconut source)
        if _coconut.bool():  #214 (line in Coconut source)
            return Codecs.last(_coconut_partial(hasCodec, args[0]), name)  #214 (line in Coconut source)
        _coconut_case_match_to_2 = hasItemCodec(tp)  #215 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #217 (line in Coconut source)
            _coconut_case__coconut_match_set_name_b_1 = _coconut_sentinel  #217 (line in Coconut source)
            _coconut_case_b_2 = _coconut_sentinel  #217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left):  #217 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #217 (line in Coconut source)
                _coconut_case__coconut_match_set_name_b_1 = _coconut_match_temp_6[0]  #217 (line in Coconut source)
                _coconut_case_match_check_2 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_2:  #217 (line in Coconut source)
            _coconut_case_b_2 = _coconut_case__coconut_match_set_name_b_1  #217 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #217 (line in Coconut source)
            return Codecs.match_(_coconut_case_b_2, name)  #217 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #218 (line in Coconut source)
                _coconut_case__coconut_match_set_name_codec_1 = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_case_codec_1 = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Right):  #218 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #218 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_codec_1 = _coconut_match_temp_7[0]  #218 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #218 (line in Coconut source)
            if _coconut_case_match_check_2:  #218 (line in Coconut source)
                _coconut_case_codec_1 = _coconut_case__coconut_match_set_name_codec_1  #218 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #218 (line in Coconut source)
                return Codecs.table(_coconut_case_codec_1, name)  #218 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #216 (line in Coconut source)
                    _coconut.match_already_handled()  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #216 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #216 (line in Coconut source)

        raise _coconut_MatchError('match hasItemCodec(tp):', _coconut_case_match_to_2)  #216 (line in Coconut source)

else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, name', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "name": '_coconut.typing.Union[str, Key]', "return": 'Codec[T.Any, T.Any]'})  #191 (line in Coconut source)
    def _codec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #190 (line in Coconut source)
        if not _coconut_match_check_1:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #192 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #192 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_1 = True  #192 (line in Coconut source)
            if _coconut_match_check_1:  #192 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #192 (line in Coconut source)
                name = _coconut_match_set_name_name  #192 (line in Coconut source)
                if (defines)(origin, "__hasCodec__"):  #192 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__hasCodec__"))(name)  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_1 = False  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #193 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #193 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_9  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #193 (line in Coconut source)
                args = _coconut_match_set_name_args  #193 (line in Coconut source)
                name = _coconut_match_set_name_name  #193 (line in Coconut source)
                if origin in (Maybe, Just):  #193 (line in Coconut source)

                    return _coconut_tail_call_of(dioptional)(hasCodec(args[0] if args else T.Any, name))  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_1 = False  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #194 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #194 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #194 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_10  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                args = _coconut_match_set_name_args  #194 (line in Coconut source)
                name = _coconut_match_set_name_name  #194 (line in Coconut source)
                if type(None) in args:  #194 (line in Coconut source)

                    _coconut_where_inner_0 = T.Union[tuple((arg for arg in args if arg is not type(None)))]  #198 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(lambda x: nothing if x is None else Just(x), _coconut_partial(maybe, None, ident), dioptional(hasCodec(_coconut_where_inner_0, name)))  # type: ignore  #195 (line in Coconut source)

                else:  #194 (line in Coconut source)
                    _coconut_match_check_1 = False  #194 (line in Coconut source)

        if not _coconut_match_check_1:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #199 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #199 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_11  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #199 (line in Coconut source)
                args = _coconut_match_set_name_args  #199 (line in Coconut source)
                name = _coconut_match_set_name_name  #199 (line in Coconut source)
                if origin in _collections:  #199 (line in Coconut source)

                    of_values, of_tables = _collections[origin]  #200 (line in Coconut source)
                    _coconut_case_match_to_1 = hasItemCodec(args[0] if args else T.Any)  #201 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #202 (line in Coconut source)
                    if TYPE_CHECKING:  #202 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #202 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #202 (line in Coconut source)
                        b = _coconut_sentinel  #202 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #202 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #202 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #202 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #202 (line in Coconut source)
                    if _coconut_case_match_check_1:  #202 (line in Coconut source)
                        b = _coconut_match_set_name_b  #202 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
                        return _coconut_tail_call_of(of_values)(b, name)  #203 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #204 (line in Coconut source)
                        if TYPE_CHECKING:  #204 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #204 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_sentinel  #204 (line in Coconut source)
                            codec = _coconut_sentinel  #204 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #204 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #204 (line in Coconut source)
                                _coconut_match_set_name_codec = _coconut_match_temp_5[0]  #204 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #204 (line in Coconut source)
                        if _coconut_case_match_check_1:  #204 (line in Coconut source)
                            codec = _coconut_match_set_name_codec  #204 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #204 (line in Coconut source)
                            return _coconut_tail_call_of(of_tables)(codec, name)  #205 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #201 (line in Coconut source)
                        if TYPE_CHECKING:  #201 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #201 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #201 (line in Coconut source)
                                _coconut.match_already_handled()  #201 (line in Coconut source)
                            else:  #201 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_1)  #201 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #201 (line in Coconut source)

                else:  #199 (line in Coconut source)
                    _coconut_match_check_1 = False  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #206 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #206 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_12  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #206 (line in Coconut source)
                args = _coconut_match_set_name_args  #206 (line in Coconut source)
                name = _coconut_match_set_name_name  #206 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, T.Mapping):  #206 (line in Coconut source)

                    _coconut_where_key_type_0, _coconut_where_val_type_0 = args or (str, T.Any)  #208 (line in Coconut source)
                    return _coconut_tail_call_of(Codecs.map)(hasCodec(_coconut_where_key_type_0, "key"), hasCodec(_coconut_where_val_type_0, "val"), name)  #207 (line in Coconut source)

                else:  #206 (line in Coconut source)
                    _coconut_match_check_1 = False  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                if _coconut_match_args[0] == All:  #209 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #209 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.all)(name)  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                if _coconut_match_args[0] == Any:  #210 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #210 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_14  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                name = _coconut_match_set_name_name  #210 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.any)(name)  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                if _coconut_match_args[0] == Sum:  #211 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #211 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #211 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                args = _coconut_match_set_name_args  #211 (line in Coconut source)
                name = _coconut_match_set_name_name  #211 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.sum)(_coconut_partial(hasCodec, args[0]), name)  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                if _coconut_match_args[0] == Product:  #212 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #212 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #212 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_16  #212 (line in Coconut source)
                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                        _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                args = _coconut_match_set_name_args  #212 (line in Coconut source)
                name = _coconut_match_set_name_name  #212 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.product)(_coconut_partial(hasCodec, args[0]), name)  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                if _coconut_match_args[0] == First:  #213 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #213 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #213 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_17  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                args = _coconut_match_set_name_args  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.first)(_coconut_partial(hasCodec, args[0]), name)  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                if _coconut_match_args[0] == Last:  #214 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #214 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #214 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_18  #214 (line in Coconut source)
                    if not _coconut_match_kwargs:  #214 (line in Coconut source)
                        _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                args = _coconut_match_set_name_args  #214 (line in Coconut source)
                name = _coconut_match_set_name_name  #214 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.last)(_coconut_partial(hasCodec, args[0]), name)  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #215 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #215 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_19  #215 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_match_check_1:  #215 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #215 (line in Coconut source)
                name = _coconut_match_set_name_name  #215 (line in Coconut source)

                _coconut_case_match_to_2 = hasItemCodec(tp)  #216 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #217 (line in Coconut source)
                if TYPE_CHECKING:  #217 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #217 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #217 (line in Coconut source)
                    b = _coconut_sentinel  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Left):  #217 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_6[0]  #217 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #217 (line in Coconut source)
                if _coconut_case_match_check_2:  #217 (line in Coconut source)
                    b = _coconut_match_set_name_b  #217 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #217 (line in Coconut source)
                    return _coconut_tail_call_of(Codecs.match_)(b, name)  #217 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #218 (line in Coconut source)
                    if TYPE_CHECKING:  #218 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #218 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_sentinel  #218 (line in Coconut source)
                        codec = _coconut_sentinel  #218 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #218 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #218 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_match_temp_7[0]  #218 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #218 (line in Coconut source)
                    if _coconut_case_match_check_2:  #218 (line in Coconut source)
                        codec = _coconut_match_set_name_codec  #218 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #218 (line in Coconut source)
                        return _coconut_tail_call_of(Codecs.table)(codec, name)  #218 (line in Coconut source)


                if _coconut_case_match_check_2 is False:  #216 (line in Coconut source)
                    if TYPE_CHECKING:  #216 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #216 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #216 (line in Coconut source)
                            _coconut.match_already_handled()  #216 (line in Coconut source)
                        else:  #216 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #216 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #216 (line in Coconut source)

                raise _coconut_MatchError('match hasItemCodec(tp):', _coconut_case_match_to_2)  #216 (line in Coconut source)


        if _coconut_match_check_1 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _codec:', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




__all__ = [  #221 (line in Coconut source)
    "TomlOptions",  #222 (line in Coconut source)
    "genericCodec",  #223 (line in Coconut source)
    "genericCodecWithOptions",  #224 (line in Coconut source)
    "stripTypeNamePrefix",  #225 (line in Coconut source)
    "stripTypeNameOptions",  #226 (line in Coconut source)
    "stripTypeNameCodec",  #227 (line in Coconut source)
    "ByteStringAsText",  #228 (line in Coconut source)
    "ByteStringAsBytes",  #229 (line in Coconut source)
    "hasItemCodec",  #230 (line in Coconut source)
    "hasCodec"]  #231 (line in Coconut source)
