#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4f8735b

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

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
from prelude.Toml.Codec import Combinator as Codecs  #44 (line in Coconut source)
from prelude.Toml.Codec.Di import dimap  #45 (line in Coconut source)
from prelude.Toml.Codec.Di import dioptional  #45 (line in Coconut source)
from prelude.Toml.Codec.Types import Codec  #46 (line in Coconut source)
from prelude.Toml.Codec.Types import TomlState  #46 (line in Coconut source)
from prelude.Toml.Codec.Types import _read  #46 (line in Coconut source)
from prelude.Toml.Codec.Types import _written  #46 (line in Coconut source)
from prelude.Toml.Type.Key import Key  #47 (line in Coconut source)
from prelude.Validation import Success  #48 (line in Coconut source)
from prelude.typevars import TypeForm  #49 (line in Coconut source)
from prelude.util import field_types  #50 (line in Coconut source)
from prelude.util import type_parts  #50 (line in Coconut source)


class TomlOptions(_coconut.NamedTuple("TomlOptions", [("tomlOptionsFieldModifier", '_coconut.typing.Callable[[T.Any, str], str]')])):  #53 (line in Coconut source)
    """
    data TomlOptions a = TomlOptions {tomlOptionsFieldModifier :: Proxy a -> String -> String}
    -- the name in TOML for a field, given the type
    """  #57 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('tomlOptionsFieldModifier',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        tomlOptionsFieldModifier: _coconut.typing.Callable[[T.Any, str], str]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tomlOptionsFieldModifier,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tomlOptionsFieldModifier',))  #53 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def genericCodec(tp: T.Type[_coconut_typevar_A_0]) -> Codec[_coconut_typevar_A_0, _coconut_typevar_A_0]:  #60 (line in Coconut source)
    """
    genericCodec :: (Generic a, GenericCodec (Rep a)) => TomlCodec a
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(genericCodecWithOptions)(TomlOptions(lambda _, name: name), tp)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericCodec)  #60 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def genericCodecWithOptions(options: TomlOptions, tp: T.Type[_coconut_typevar_A_1]) -> Codec[_coconut_typevar_A_1, _coconut_typevar_A_1]:  #67 (line in Coconut source)
    """
    genericCodecWithOptions :: (Generic a, GenericCodec (Rep a), Typeable a) => TomlOptions a -> TomlCodec a
    """  #70 (line in Coconut source)
    origin, args = type_parts(tp)  #71 (line in Coconut source)
    if not (hasattr)(origin, "_fields"):  #72 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("a data type with one constructor", origin)  #73 (line in Coconut source)
    codecs = [(  #74 (line in Coconut source)
            name,  #76 (line in Coconut source)
            hasCodec(field_type, Key((options.tomlOptionsFieldModifier(origin, name),))))  #77 (line in Coconut source)
        for name, field_type in field_types(origin, args).items()]  #79 (line in Coconut source)
    return _coconut_tail_call_of(Codec)(  #81 (line in Coconut source)
        lambda toml: asTypeOf(traverse(lambda item: _read(item[1], toml), codecs), Success([])).__fmap__(  #82 (line in Coconut source)
            lambda xs: origin(*xs)),  #83 (line in Coconut source)
        lambda x: TomlState(lambda toml: (  #85 (line in Coconut source)
            Just(x),  #86 (line in Coconut source)
            reduce(  #87 (line in Coconut source)
                lambda t, item: _written(item[1], getattr(x, item[0])).unTomlState(t)[1],  #88 (line in Coconut source)
                codecs,  #89 (line in Coconut source)
                toml))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericCodecWithOptions)  #67 (line in Coconut source)


def stripTypeNamePrefix(tp: T.Any, name: str) -> str:  #96 (line in Coconut source)
    """
    stripTypeNamePrefix :: Typeable a => Proxy a -> String -> String
    -- userName as a field of a User is name; if it doesn't start with the
    --  name of the type, it's what's from the first capital on
    """  #101 (line in Coconut source)
    start = _lower(getattr(tp, "__name__", ""))  #102 (line in Coconut source)
    rest = (  #103 (line in Coconut source)
        name[len(start):]  #104 (line in Coconut source)
        if start and name.startswith(start)  #105 (line in Coconut source)
        else name.lstrip("abcdefghijklmnopqrstuvwxyz"))  #106 (line in Coconut source)
    return _lower(rest.lstrip("_")) or name  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTypeNamePrefix)  #96 (line in Coconut source)


def _lower(name: str) -> str:  #111 (line in Coconut source)
    return name[:1].lower() + name[1:]  #111 (line in Coconut source)


#: stripTypeNameOptions :: Typeable a => TomlOptions a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower)  #111 (line in Coconut source)


stripTypeNameOptions = TomlOptions(stripTypeNamePrefix)  #115 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def stripTypeNameCodec(tp: T.Type[_coconut_typevar_A_2]) -> Codec[_coconut_typevar_A_2, _coconut_typevar_A_2]:  #118 (line in Coconut source)
    """
    stripTypeNameCodec :: (Generic a, GenericCodec (Rep a), Typeable a) => TomlCodec a
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(genericCodecWithOptions)(stripTypeNameOptions, tp)  #122 (line in Coconut source)


# Which way to write bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTypeNameCodec)  #118 (line in Coconut source)


class ByteStringAsText(_coconut.NamedTuple("ByteStringAsText", [("unByteStringAsText", 'bytes')]), Wrapper):  #128 (line in Coconut source)
    """
    newtype ByteStringAsText = ByteStringAsText {unByteStringAsText :: ByteString}
    """  #131 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('unByteStringAsText',)  #128 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        unByteStringAsText: bytes  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unByteStringAsText,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #128 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #128 (line in Coconut source)
        __iter_getitem__ = None  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unByteStringAsText',))  #128 (line in Coconut source)

class ByteStringAsBytes(_coconut.NamedTuple("ByteStringAsBytes", [("unByteStringAsBytes", 'bytes')]), Wrapper):  #134 (line in Coconut source)
    """
    newtype ByteStringAsBytes = ByteStringAsBytes {unByteStringAsBytes :: ByteString}
    -- as an array of numbers
    """  #138 (line in Coconut source)


    # Codecs by type:


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('unByteStringAsBytes',)  #134 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #134 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #134 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        unByteStringAsBytes: bytes  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unByteStringAsBytes,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #134 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #134 (line in Coconut source)
        __iter_getitem__ = None  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unByteStringAsBytes',))  #134 (line in Coconut source)

_value_types = {  #144 (line in Coconut source)
    bool: _Bool,  #145 (line in Coconut source)
    int: _Integer,  #146 (line in Coconut source)
    float: _Double,  #147 (line in Coconut source)
    str: _Text,  #148 (line in Coconut source)
    Natural: _Natural,  #149 (line in Coconut source)
    Word64: _Word,  #150 (line in Coconut source)
    Word8: _Word8,  #151 (line in Coconut source)
    ZonedTime: _ZonedTime,  #152 (line in Coconut source)
    LocalTime: _LocalTime,  #153 (line in Coconut source)
    Day: _Day,  #154 (line in Coconut source)
    TimeOfDay: _TimeOfDay,  #155 (line in Coconut source)
    ByteStringAsText: iso(((lambda _coconut_obj: _coconut_obj.unByteStringAsText) if TYPE_CHECKING else _coconut.operator.attrgetter("unByteStringAsText")), ByteStringAsText).__andThen__(  #156 (line in Coconut source)
        _ByteString),  #157 (line in Coconut source)
    ByteStringAsBytes: iso(((lambda _coconut_obj: _coconut_obj.unByteStringAsBytes) if TYPE_CHECKING else _coconut.operator.attrgetter("unByteStringAsBytes")), ByteStringAsBytes).__andThen__(  #159 (line in Coconut source)
        _ByteStringArray)}  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def hasItemCodec(tp: T.Any) -> Either[T.Any, Codec[T.Any, T.Any]]:  #165 (line in Coconut source)
    """
    hasItemCodec :: HasItemCodec a => Either (TomlBiMap a AnyValue) (TomlCodec a)
    -- for what's in a list: a Value, or a table
    """  #169 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #171 (line in Coconut source)


    return _coconut_tail_call_of(_item)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasItemCodec)  #165 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    def _item(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Either[T.Any, Codec[T.Any, T.Any]]:  #174 (line in Coconut source)

        _coconut_case_origin_0 = origin  #180 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__hasItemCodec__"):  #184 (line in Coconut source)
            return method(_coconut_case_origin_0, "__hasItemCodec__")()  #185 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #186 (line in Coconut source)
        if _coconut_case_origin_1 in _value_types:  #186 (line in Coconut source)
            return Left(_value_types[_coconut_case_origin_1])  #186 (line in Coconut source)
        _coconut_case_item_0 = origin  #187 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            return either(  #188 (line in Coconut source)
                lambda b: Left(_Array(b)),  #189 (line in Coconut source)
                lambda _: noInstance(  #190 (line in Coconut source)
                    "HasItemCodec (since TOML doesn't have arrays of arrays of tables)", list),  #191 (line in Coconut source)
                hasItemCodec(args[0] if args else T.Any))  #193 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #195 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_2):  #195 (line in Coconut source)
            return Left(_EnumBounded(_coconut_case_origin_2))  #195 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #196 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_3, type) and (issubclass)(_coconut_case_origin_3, Wrapper):  #196 (line in Coconut source)
            _coconut_case_match_to_0 = hasItemCodec(next(iter(field_types(_coconut_case_origin_3, args).values())))  #197 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #198 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #198 (line in Coconut source)
                _coconut_case_b_0 = _coconut.unmatched  #198 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #198 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #198 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0[0]  #198 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_case_match_check_0:  #198 (line in Coconut source)
                _coconut_case_b_0 = _coconut_match_set_name_b  #198 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
                return Left(iso(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), _coconut_case_origin_3).__andThen__(_coconut_case_b_0))  #198 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
                if TYPE_CHECKING:  #199 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
                    _coconut_match_set_name_codec = _coconut.unmatched  #199 (line in Coconut source)
                    codec = _coconut.unmatched  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #199 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut_match_temp_1[0]  #199 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #199 (line in Coconut source)
                if _coconut_case_match_check_0:  #199 (line in Coconut source)
                    codec = _coconut_match_set_name_codec  #199 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
                    return Right(dimap(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), _coconut_case_origin_3, codec))  #199 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #197 (line in Coconut source)
                        _coconut.match_already_handled()  #197 (line in Coconut source)
                    else:  #197 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #197 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #197 (line in Coconut source)

            raise _coconut_MatchError('match hasItemCodec(next(iter(field_types(origin, args).values()))):', _coconut_case_match_to_0)  #197 (line in Coconut source)

        _coconut_case_origin_4 = _coconut_sentinel  #200 (line in Coconut source)
        _coconut_case_tp_0 = tp  #200 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_4, "_fields"):  #200 (line in Coconut source)
            return Right(genericCodec(_coconut_case_tp_0))  #200 (line in Coconut source)
        _coconut_case_item_1 = origin  #201 (line in Coconut source)
        if _coconut.bool():  #201 (line in Coconut source)
            raise TypeError(  #202 (line in Coconut source)
                "use ByteStringAsText or ByteStringAsBytes to say how to write bytes in TOML")  #203 (line in Coconut source)
        return noInstance("HasItemCodec", tp)  #205 (line in Coconut source)


else:  #174 (line in Coconut source)
    @_coconut_tco  #174 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Either[T.Any, Codec[T.Any, T.Any]]'})  #174 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #180 (line in Coconut source)
                if (defines)(origin, "__hasItemCodec__"):  #184 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__hasItemCodec__"))()  #185 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_0 = False  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #186 (line in Coconut source)
                if origin in _value_types:  #186 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_value_types[origin])  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_0 = False  #186 (line in Coconut source)

        if not _coconut_match_check_0:  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                if _coconut_match_args[0] == list:  #187 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                args = _coconut_match_set_name_args  #187 (line in Coconut source)

                return _coconut_tail_call_of(either)(  #188 (line in Coconut source)
                    lambda b: Left(_Array(b)),  #189 (line in Coconut source)
                    lambda _: noInstance(  #190 (line in Coconut source)
                        "HasItemCodec (since TOML doesn't have arrays of arrays of tables)", list),  #191 (line in Coconut source)
                    hasItemCodec(args[0] if args else T.Any))  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #195 (line in Coconut source)
                if not _coconut_match_kwargs:  #195 (line in Coconut source)
                    _coconut_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_match_check_0:  #195 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #195 (line in Coconut source)
                if _is_enumeration(origin):  #195 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(_EnumBounded(origin))  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    _coconut_match_check_0 = False  #195 (line in Coconut source)

        if not _coconut_match_check_0:  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_0 = True  #196 (line in Coconut source)
            if _coconut_match_check_0:  #196 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #196 (line in Coconut source)
                args = _coconut_match_set_name_args  #196 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #196 (line in Coconut source)

                    _coconut_case_match_to_0 = hasItemCodec(next(iter(field_types(origin, args).values())))  #197 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
                    if TYPE_CHECKING:  #198 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #198 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut.unmatched  #198 (line in Coconut source)
                        b = _coconut.unmatched  #198 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #198 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #198 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_0[0]  #198 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
                    if _coconut_case_match_check_0:  #198 (line in Coconut source)
                        b = _coconut_match_set_name_b  #198 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(iso(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), origin).__andThen__(b))  #198 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
                        if TYPE_CHECKING:  #199 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut.unmatched  #199 (line in Coconut source)
                            codec = _coconut.unmatched  #199 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #199 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #199 (line in Coconut source)
                                _coconut_match_set_name_codec = _coconut_match_temp_1[0]  #199 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #199 (line in Coconut source)
                        if _coconut_case_match_check_0:  #199 (line in Coconut source)
                            codec = _coconut_match_set_name_codec  #199 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
                            return _coconut_tail_call_of(Right)(dimap(((lambda _coconut_obj: _coconut_obj.unwrap()) if TYPE_CHECKING else _coconut.operator.methodcaller("unwrap")), origin, codec))  #199 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
                        if TYPE_CHECKING:  #197 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #197 (line in Coconut source)
                                _coconut.match_already_handled()  #197 (line in Coconut source)
                            else:  #197 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #197 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #197 (line in Coconut source)

                    raise _coconut_MatchError('match hasItemCodec(next(iter(field_types(origin, args).values()))):', _coconut_case_match_to_0)  #197 (line in Coconut source)

                else:  #196 (line in Coconut source)
                    _coconut_match_check_0 = False  #196 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #200 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #200 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #200 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(genericCodec(tp))  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_0 = False  #200 (line in Coconut source)

        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 3:  #201 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  #201 (line in Coconut source)
                        _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)

                raise TypeError(  #202 (line in Coconut source)
                    "use ByteStringAsText or ByteStringAsBytes to say how to write bytes in TOML")  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #205 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasItemCodec", tp)  #205 (line in Coconut source)



        if _coconut_match_check_0 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




def _is_enumeration(origin: T.Any) -> bool:  #208 (line in Coconut source)
    _coconut_where_variants_0 = getattr(origin, "__union_variants__", ())  #210 (line in Coconut source)


    return bool(_coconut_where_variants_0) and all((not variant._fields for variant in _coconut_where_variants_0))  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #208 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def hasCodec(tp: TypeForm[_coconut_typevar_A_3], name: _coconut.typing.Union[str, Key]) -> Codec[T.Any, _coconut_typevar_A_3]:  #213 (line in Coconut source)
    """
    hasCodec :: HasCodec a => Key -> TomlCodec a
    """  #216 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #218 (line in Coconut source)


    #: The codecs for a collection of what's in a list: of values, and of tables.
    return _coconut_tail_call_of(_codec)(_coconut_where_origin_1, _coconut_where_args_1, tp, name)  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasCodec)  #213 (line in Coconut source)


_collections = {  #222 (line in Coconut source)
    list: (Codecs.arrayOf, Codecs.list),  #223 (line in Coconut source)
    NonEmpty: (Codecs.arrayNonEmptyOf, Codecs.nonEmpty),  #224 (line in Coconut source)
    frozenset: (Codecs.arraySetOf, Codecs.set)}  #225 (line in Coconut source)


if TYPE_CHECKING:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def _codec(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, name: _coconut.typing.Union[str, Key]) -> Codec[T.Any, T.Any]:  #229 (line in Coconut source)

        _coconut_case_origin_5 = origin  #236 (line in Coconut source)
        if (defines)(_coconut_case_origin_5, "__hasCodec__"):  #241 (line in Coconut source)
            return method(_coconut_case_origin_5, "__hasCodec__")(name)  #242 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #243 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just):  #243 (line in Coconut source)
            return dioptional(  #243 (line in Coconut source)
                hasCodec(args[0] if args else T.Any, name))  #244 (line in Coconut source)
        _coconut_case_item_2 = origin  #246 (line in Coconut source)
        if _coconut.bool():  #246 (line in Coconut source)
            if type(None) in args:  #246 (line in Coconut source)
                _coconut_where_inner_0 = T.Union[tuple((arg for arg in args if arg is not type(None)))]  #250 (line in Coconut source)
                return dimap(lambda x: nothing if x is None else Just(x), _coconut_partial(maybe, None, ident), dioptional(hasCodec(_coconut_where_inner_0, name)))  # type: ignore  #247 (line in Coconut source)

        _coconut_case_origin_7 = _coconut_case_args_0 = _coconut_sentinel  #251 (line in Coconut source)
        if _coconut_case_origin_7 in _collections:  #251 (line in Coconut source)
            of_values, of_tables = _collections[_coconut_case_origin_7]  #252 (line in Coconut source)
            _coconut_case_match_to_1 = hasItemCodec(_coconut_case_args_0[0] if _coconut_case_args_0 else T.Any)  #253 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #254 (line in Coconut source)
                _coconut_case__coconut_match_set_name_b_0 = _coconut.unmatched  #254 (line in Coconut source)
                _coconut_case_b_1 = _coconut.unmatched  #254 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #254 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #254 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_b_0 = _coconut_match_temp_4[0]  #254 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #254 (line in Coconut source)
            if _coconut_case_match_check_1:  #254 (line in Coconut source)
                _coconut_case_b_1 = _coconut_case__coconut_match_set_name_b_0  #254 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #254 (line in Coconut source)
                return of_values(_coconut_case_b_1, name)  #255 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #256 (line in Coconut source)
                if TYPE_CHECKING:  #256 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #256 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_codec_0 = _coconut.unmatched  #256 (line in Coconut source)
                    _coconut_case_codec_0 = _coconut.unmatched  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #256 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #256 (line in Coconut source)
                        _coconut_case__coconut_match_set_name_codec_0 = _coconut_match_temp_5[0]  #256 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #256 (line in Coconut source)
                if _coconut_case_match_check_1:  #256 (line in Coconut source)
                    _coconut_case_codec_0 = _coconut_case__coconut_match_set_name_codec_0  #256 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
                    return of_tables(_coconut_case_codec_0, name)  #257 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #253 (line in Coconut source)
                if TYPE_CHECKING:  #253 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #253 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #253 (line in Coconut source)
                        _coconut.match_already_handled()  #253 (line in Coconut source)
                    else:  #253 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #253 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #253 (line in Coconut source)

            return None  #251 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #258 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_8, type) and (issubclass)(_coconut_case_origin_8, T.Mapping):  #263 (line in Coconut source)
            _coconut_where_key_type_0, _coconut_where_val_type_0 = _coconut_case_args_1 or (str, T.Any)  #266 (line in Coconut source)
            return Codecs.map(hasCodec(_coconut_where_key_type_0, "key"), hasCodec(_coconut_where_val_type_0, "val"), name)  #265 (line in Coconut source)

        _coconut_case_item_3 = origin  #267 (line in Coconut source)
        if _coconut.bool():  #267 (line in Coconut source)
            return Codecs.all(name)  #267 (line in Coconut source)
        _coconut_case_item_4 = origin  #268 (line in Coconut source)
        if _coconut.bool():  #268 (line in Coconut source)
            return Codecs.any(name)  #268 (line in Coconut source)
        _coconut_case_item_5 = origin  #269 (line in Coconut source)
        if _coconut.bool():  #269 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #269 (line in Coconut source)
            return Codecs.sum(_coconut_partial(hasCodec, _coconut_case_args_2[0]), name)  #269 (line in Coconut source)
        _coconut_case_item_6 = origin  #270 (line in Coconut source)
        if _coconut.bool():  #270 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #270 (line in Coconut source)
            return Codecs.product(_coconut_partial(hasCodec, _coconut_case_args_3[0]), name)  #270 (line in Coconut source)
        _coconut_case_item_7 = origin  #271 (line in Coconut source)
        if _coconut.bool():  #271 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #271 (line in Coconut source)
            return Codecs.first(_coconut_partial(hasCodec, _coconut_case_args_4[0]), name)  #271 (line in Coconut source)
        _coconut_case_item_8 = origin  #272 (line in Coconut source)
        if _coconut.bool():  #272 (line in Coconut source)
            _coconut_case_args_5 = _coconut_sentinel  #272 (line in Coconut source)
            return Codecs.last(_coconut_partial(hasCodec, _coconut_case_args_5[0]), name)  #272 (line in Coconut source)
        _coconut_case_match_to_2 = hasItemCodec(tp)  #273 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #275 (line in Coconut source)
            _coconut_case__coconut_match_set_name_b_1 = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_case_b_2 = _coconut.unmatched  #275 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #275 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #275 (line in Coconut source)
                _coconut_case__coconut_match_set_name_b_1 = _coconut_match_temp_6[0]  #275 (line in Coconut source)
                _coconut_case_match_check_2 = True  #275 (line in Coconut source)
        if _coconut_case_match_check_2:  #275 (line in Coconut source)
            _coconut_case_b_2 = _coconut_case__coconut_match_set_name_b_1  #275 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #275 (line in Coconut source)
            return Codecs.match_(_coconut_case_b_2, name)  #275 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #276 (line in Coconut source)
                _coconut_case__coconut_match_set_name_codec_1 = _coconut.unmatched  #276 (line in Coconut source)
                _coconut_case_codec_1 = _coconut.unmatched  #276 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #276 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #276 (line in Coconut source)
                    _coconut_case__coconut_match_set_name_codec_1 = _coconut_match_temp_7[0]  #276 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #276 (line in Coconut source)
            if _coconut_case_match_check_2:  #276 (line in Coconut source)
                _coconut_case_codec_1 = _coconut_case__coconut_match_set_name_codec_1  #276 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #276 (line in Coconut source)
                return Codecs.table(_coconut_case_codec_1, name)  #276 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #274 (line in Coconut source)
                    _coconut.match_already_handled()  #274 (line in Coconut source)
                else:  #274 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #274 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #274 (line in Coconut source)

        raise _coconut_MatchError('match hasItemCodec(tp):', _coconut_case_match_to_2)  #274 (line in Coconut source)

else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, name', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "name": '_coconut.typing.Union[str, Key]', "return": 'Codec[T.Any, T.Any]'})  #229 (line in Coconut source)
    def _codec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #229 (line in Coconut source)
        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #236 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #236 (line in Coconut source)
                name = _coconut_match_set_name_name  #236 (line in Coconut source)
                if (defines)(origin, "__hasCodec__"):  #241 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__hasCodec__"))(name)  #242 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut_match_check_1 = False  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #243 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #243 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_9  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #243 (line in Coconut source)
                args = _coconut_match_set_name_args  #243 (line in Coconut source)
                name = _coconut_match_set_name_name  #243 (line in Coconut source)
                if origin in (Maybe, Just):  #243 (line in Coconut source)

                    return _coconut_tail_call_of(dioptional)(  #243 (line in Coconut source)
                        hasCodec(args[0] if args else T.Any, name))  #244 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_1 = False  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #246 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #246 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #246 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_10  #246 (line in Coconut source)
                    if not _coconut_match_kwargs:  #246 (line in Coconut source)
                        _coconut_match_check_1 = True  #246 (line in Coconut source)
            if _coconut_match_check_1:  #246 (line in Coconut source)
                args = _coconut_match_set_name_args  #246 (line in Coconut source)
                name = _coconut_match_set_name_name  #246 (line in Coconut source)
                if type(None) in args:  #246 (line in Coconut source)

                    _coconut_where_inner_0 = T.Union[tuple((arg for arg in args if arg is not type(None)))]  #250 (line in Coconut source)
                    return _coconut_tail_call_of(dimap)(lambda x: nothing if x is None else Just(x), _coconut_partial(maybe, None, ident), dioptional(hasCodec(_coconut_where_inner_0, name)))  # type: ignore  #247 (line in Coconut source)

                else:  #246 (line in Coconut source)
                    _coconut_match_check_1 = False  #246 (line in Coconut source)

        if not _coconut_match_check_1:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #251 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #251 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_11  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_1 = True  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                args = _coconut_match_set_name_args  #251 (line in Coconut source)
                name = _coconut_match_set_name_name  #251 (line in Coconut source)
                if origin in _collections:  #251 (line in Coconut source)

                    of_values, of_tables = _collections[origin]  #252 (line in Coconut source)
                    _coconut_case_match_to_1 = hasItemCodec(args[0] if args else T.Any)  #253 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #254 (line in Coconut source)
                    if TYPE_CHECKING:  #254 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #254 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut.unmatched  #254 (line in Coconut source)
                        b = _coconut.unmatched  #254 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #254 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #254 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #254 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #254 (line in Coconut source)
                    if _coconut_case_match_check_1:  #254 (line in Coconut source)
                        b = _coconut_match_set_name_b  #254 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #254 (line in Coconut source)
                        return _coconut_tail_call_of(of_values)(b, name)  #255 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #256 (line in Coconut source)
                        if TYPE_CHECKING:  #256 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #256 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut.unmatched  #256 (line in Coconut source)
                            codec = _coconut.unmatched  #256 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #256 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #256 (line in Coconut source)
                                _coconut_match_set_name_codec = _coconut_match_temp_5[0]  #256 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #256 (line in Coconut source)
                        if _coconut_case_match_check_1:  #256 (line in Coconut source)
                            codec = _coconut_match_set_name_codec  #256 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #256 (line in Coconut source)
                            return _coconut_tail_call_of(of_tables)(codec, name)  #257 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #253 (line in Coconut source)
                        if TYPE_CHECKING:  #253 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #253 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #253 (line in Coconut source)
                                _coconut.match_already_handled()  #253 (line in Coconut source)
                            else:  #253 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_1)  #253 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #253 (line in Coconut source)

                else:  #251 (line in Coconut source)
                    _coconut_match_check_1 = False  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #258 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #258 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_12  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_1 = True  #258 (line in Coconut source)
            if _coconut_match_check_1:  #258 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #258 (line in Coconut source)
                args = _coconut_match_set_name_args  #258 (line in Coconut source)
                name = _coconut_match_set_name_name  #258 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, T.Mapping):  #263 (line in Coconut source)

                    _coconut_where_key_type_0, _coconut_where_val_type_0 = args or (str, T.Any)  #266 (line in Coconut source)
                    return _coconut_tail_call_of(Codecs.map)(hasCodec(_coconut_where_key_type_0, "key"), hasCodec(_coconut_where_val_type_0, "val"), name)  #265 (line in Coconut source)

                else:  #263 (line in Coconut source)
                    _coconut_match_check_1 = False  #258 (line in Coconut source)

        if not _coconut_match_check_1:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                if _coconut_match_args[0] == All:  #267 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #267 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #267 (line in Coconut source)
                    if not _coconut_match_kwargs:  #267 (line in Coconut source)
                        _coconut_match_check_1 = True  #267 (line in Coconut source)
            if _coconut_match_check_1:  #267 (line in Coconut source)
                name = _coconut_match_set_name_name  #267 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.all)(name)  #267 (line in Coconut source)

        if not _coconut_match_check_1:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                if _coconut_match_args[0] == Any:  #268 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #268 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_14  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_1 = True  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                name = _coconut_match_set_name_name  #268 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.any)(name)  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                if _coconut_match_args[0] == Sum:  #269 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #269 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #269 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                args = _coconut_match_set_name_args  #269 (line in Coconut source)
                name = _coconut_match_set_name_name  #269 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.sum)(_coconut_partial(hasCodec, args[0]), name)  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                if _coconut_match_args[0] == Product:  #270 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #270 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #270 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_16  #270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                        _coconut_match_check_1 = True  #270 (line in Coconut source)
            if _coconut_match_check_1:  #270 (line in Coconut source)
                args = _coconut_match_set_name_args  #270 (line in Coconut source)
                name = _coconut_match_set_name_name  #270 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.product)(_coconut_partial(hasCodec, args[0]), name)  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                if _coconut_match_args[0] == First:  #271 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #271 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #271 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_17  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                args = _coconut_match_set_name_args  #271 (line in Coconut source)
                name = _coconut_match_set_name_name  #271 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.first)(_coconut_partial(hasCodec, args[0]), name)  #271 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                if _coconut_match_args[0] == Last:  #272 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #272 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #272 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_18  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_1 = True  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)
                args = _coconut_match_set_name_args  #272 (line in Coconut source)
                name = _coconut_match_set_name_name  #272 (line in Coconut source)

                return _coconut_tail_call_of(Codecs.last)(_coconut_partial(hasCodec, args[0]), name)  #272 (line in Coconut source)

        if not _coconut_match_check_1:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #273 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #273 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_19  #273 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_20  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #273 (line in Coconut source)
                name = _coconut_match_set_name_name  #273 (line in Coconut source)

                _coconut_case_match_to_2 = hasItemCodec(tp)  #274 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #275 (line in Coconut source)
                if TYPE_CHECKING:  #275 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #275 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #275 (line in Coconut source)
                    b = _coconut.unmatched  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #275 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_6[0]  #275 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #275 (line in Coconut source)
                if _coconut_case_match_check_2:  #275 (line in Coconut source)
                    b = _coconut_match_set_name_b  #275 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #275 (line in Coconut source)
                    return _coconut_tail_call_of(Codecs.match_)(b, name)  #275 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #276 (line in Coconut source)
                    if TYPE_CHECKING:  #276 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #276 (line in Coconut source)
                        _coconut_match_set_name_codec = _coconut.unmatched  #276 (line in Coconut source)
                        codec = _coconut.unmatched  #276 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #276 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #276 (line in Coconut source)
                            _coconut_match_set_name_codec = _coconut_match_temp_7[0]  #276 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #276 (line in Coconut source)
                    if _coconut_case_match_check_2:  #276 (line in Coconut source)
                        codec = _coconut_match_set_name_codec  #276 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #276 (line in Coconut source)
                        return _coconut_tail_call_of(Codecs.table)(codec, name)  #276 (line in Coconut source)


                if _coconut_case_match_check_2 is False:  #274 (line in Coconut source)
                    if TYPE_CHECKING:  #274 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #274 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #274 (line in Coconut source)
                            _coconut.match_already_handled()  #274 (line in Coconut source)
                        else:  #274 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #274 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #274 (line in Coconut source)

                raise _coconut_MatchError('match hasItemCodec(tp):', _coconut_case_match_to_2)  #274 (line in Coconut source)


        if _coconut_match_check_1 is False:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _codec', _coconut_match_args, _coconut_match_kwargs)  #229 (line in Coconut source)




__all__ = [  #279 (line in Coconut source)
    "TomlOptions",  #280 (line in Coconut source)
    "genericCodec",  #281 (line in Coconut source)
    "genericCodecWithOptions",  #282 (line in Coconut source)
    "stripTypeNamePrefix",  #283 (line in Coconut source)
    "stripTypeNameOptions",  #284 (line in Coconut source)
    "stripTypeNameCodec",  #285 (line in Coconut source)
    "ByteStringAsText",  #286 (line in Coconut source)
    "ByteStringAsBytes",  #287 (line in Coconut source)
    "hasItemCodec",  #288 (line in Coconut source)
    "hasCodec"]  #289 (line in Coconut source)
