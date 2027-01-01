#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfbb548b0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Proto3/Suite/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Suite.Class (the proto3-suite package): data types as the messages of Protocol
Buffers:

    data Person(name: str, id: int32, email: str?, friends: Person[])

    fromByteString(Person, toLazyByteString(ada)) == Right(ada)

- Fields are numbered from 1, in their order, unless ProtoField says otherwise, and are
  what .proto files call int64, double, string, bytes, and bool, if they're int, float,
  str, bytes, and bool. Proto3.Suite.Types has the others.
- A list is a repeated field, which is packed if it's of numbers, and a mapping a map.
- `str?` is an optional field, which knows whether it was sent. Others have the
  default of their type if they weren't.
- A union whose constructors have no fields is an enum. In `Suit | int`, a number that
  isn't a constructor's stays a number, and it's an error for just `Suit`.
- A union whose constructors have one field each is a oneof, whose constructors' fields
  are numbered as if they were the message's: `contact: Contact?`.
- UTCTime and NominalDiffTime are google.protobuf's Timestamp and Duration.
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



from base64 import b64decode as _b64decode  #22 (line in Coconut source)
import collections.abc as _abc  #23 (line in Coconut source)
from math import copysign as _copysign  #24 (line in Coconut source)
from struct import error as _struct_error  #25 (line in Coconut source)
from struct import pack as _pack  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.foldable import toList  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.instances import noInstance  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Nothing  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.Data.Int import FixedInt  #31 (line in Coconut source)
import prelude.Data.Int as _Int  #32 (line in Coconut source)
import prelude.Data.Word as _Word  #33 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #34 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Bool  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import BoolLit  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Bytes  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoDefinition  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnum  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumField  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoField  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessage  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageField  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOneOf  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoOption  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoPrimType  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Double  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Fixed32  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Fixed64  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Float  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Int32  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Int64  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Map  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Named  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Optional  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Prim  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Repeated  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SFixed32  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SFixed64  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SInt32  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SInt64  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Single  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import String  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import UInt32  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import UInt64  #37 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import identifier  #37 (line in Coconut source)
from prelude.Proto3.Suite.Types import ProtoField  #71 (line in Coconut source)
from prelude.Proto3.Suite.Types import Wrapper  #71 (line in Coconut source)
from prelude.Proto3.Wire.Class import fromProtoEnum  #72 (line in Coconut source)
from prelude.Proto3.Wire.Class import toProtoEnumMay  #72 (line in Coconut source)
import prelude.Proto3.Wire.Decode as _Decode  #73 (line in Coconut source)
from prelude.Proto3.Wire.Decode import BinaryError  #74 (line in Coconut source)
from prelude.Proto3.Wire.Decode import EmbeddedError  #74 (line in Coconut source)
from prelude.Proto3.Wire.Decode import LengthDelimitedField  #74 (line in Coconut source)
from prelude.Proto3.Wire.Decode import ParseError  #74 (line in Coconut source)
from prelude.Proto3.Wire.Decode import ParsedField  #74 (line in Coconut source)
from prelude.Proto3.Wire.Decode import wire_fields  #74 (line in Coconut source)
from prelude.Proto3.Wire.Encode import byteString  #82 (line in Coconut source)
from prelude.Proto3.Wire.Encode import fieldHeader  #82 (line in Coconut source)
from prelude.Proto3.Wire.Encode import in_range  #82 (line in Coconut source)
from prelude.Proto3.Wire.Encode import varint  #82 (line in Coconut source)
from prelude.Proto3.Wire.Encode import zigZagEncode  #82 (line in Coconut source)
from prelude.Proto3.Wire.Types import FieldNumber  #85 (line in Coconut source)
from prelude.Proto3.Wire.Types import WireType  #85 (line in Coconut source)
from prelude.typevars import TypeForm  #86 (line in Coconut source)
from prelude.util import _union_of  #87 (line in Coconut source)
from prelude.util import _union_variants  #87 (line in Coconut source)
from prelude.util import field_types  #87 (line in Coconut source)
from prelude.util import type_parts  #87 (line in Coconut source)
from prelude.util import unalias  #87 (line in Coconut source)


class Message(T.Protocol):  #90 (line in Coconut source)
    """
    class Message a where
      encodeMessage :: FieldNumber -> a -> MessageBuilder
      decodeMessage :: FieldNumber -> Parser RawMessage a
    -- overridden by __encodeMessage__, which gives a message's bytes, and a static
    --  __decodeMessage__, which reads them, and can raise a ParseError
    """  #97 (line in Coconut source)
    def __encodeMessage__(self) -> bytes:  #98 (line in Coconut source)
        ...  #98 (line in Coconut source)

    @staticmethod  #99 (line in Coconut source)
    def __decodeMessage__(bs: bytes, /) -> T.Any:  #100 (line in Coconut source)
        ...  #100 (line in Coconut source)


    # Names:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #100 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #100 (line in Coconut source)

class _Naming(_coconut.NamedTuple("_Naming", [("name", '_coconut.typing.Optional[str]'), ("symbols", '_coconut.typing.Optional[T.Tuple[str, ...]]'), ("values", '_coconut.typing.Optional[T.Tuple[int, ...]]'), ("comment", 'str')])):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('name', 'symbols', 'values', 'comment')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #106 (line in Coconut source)
        symbols: _coconut.typing.Optional[T.Tuple[str, ...]]  #106 (line in Coconut source)
        values: _coconut.typing.Optional[T.Tuple[int, ...]]  #106 (line in Coconut source)
        comment: str  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, symbols, values, comment,) = _coconut.data_field_getters(4)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    def __new__(cls,  #106 (line in Coconut source)
        name: _coconut.typing.Optional[str]=None,  #107 (line in Coconut source)
        symbols: _coconut.typing.Optional[T.Tuple[str, ...]]=None,  #108 (line in Coconut source)
        values: _coconut.typing.Optional[T.Tuple[int, ...]]=None,  #109 (line in Coconut source)
        comment: str=""):  #110 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, symbols, values, comment))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #106 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "symbols": __new__.__defaults__[1], "values": __new__.__defaults__[2], "comment": __new__.__defaults__[3]}  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'symbols', 'values', 'comment'))  #106 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #114 (line in Coconut source)

def protoNamed(  #114 (line in Coconut source)
    name: _coconut.typing.Optional[str]=None,  #115 (line in Coconut source)
    symbols: _coconut.typing.Optional[_coconut.typing.Iterable[str]]=None,  #116 (line in Coconut source)
    values: _coconut.typing.Optional[_coconut.typing.Iterable[int]]=None,  #117 (line in Coconut source)
    comment: str="") -> _coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_C_0]:  #118 (line in Coconut source)
    """
    A decorator that says what a message or an enum is called in a .proto file, and
    an enum's symbols and their numbers, if they're not its constructors' names and
    positions:

        @protoNamed("Color", symbols=["RED", "BLUE"], values=[0, 5])
        union Color:
            data Red()
            data Blue()
    """  #129 (line in Coconut source)
    naming = _Naming(  #130 (line in Coconut source)
        name,  #131 (line in Coconut source)
        None if symbols is None else tuple(symbols),  #132 (line in Coconut source)
        None if values is None else tuple(values),  #133 (line in Coconut source)
        comment)  #134 (line in Coconut source)

    def decorate(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #137 (line in Coconut source)
        T.cast(T.Any, cls).__protoNaming__ = naming  # NOQA (as a decorator does)  #138 (line in Coconut source)
        return cls  #139 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorate, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #137 (line in Coconut source)


    return decorate  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(protoNamed)  #114 (line in Coconut source)


def _naming(cls: T.Any) -> _Naming:  #144 (line in Coconut source)
    return (_Naming() if (__coconut_none_coalesce_0__ := vars(cls).get("__protoNaming__")) is None else __coconut_none_coalesce_0__)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_naming)  #144 (line in Coconut source)


def nameOf(tp: T.Any) -> str:  #147 (line in Coconut source)
    """
    nameOf :: Named a => Proxy a -> String
    """  #150 (line in Coconut source)
    _coconut_where_cls_0 = type_parts(tp)[0]  #152 (line in Coconut source)


    return (_coconut_where_cls_0.__name__ if (__coconut_none_coalesce_1__ := _naming(_coconut_where_cls_0).name) is None else __coconut_none_coalesce_1__)  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameOf)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _variants(tp: T.Any) -> T.Tuple[T.Any, ...]:  #155 (line in Coconut source)
    if (_coconut.isinstance)(tp, type):  #156 (line in Coconut source)
        return _coconut_tail_call_of(_union_variants)((tp if (__coconut_none_coalesce_2__ := _union_of(tp)) is None else __coconut_none_coalesce_2__))  #156 (line in Coconut source)
    return ()  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #155 (line in Coconut source)


def is_enum(tp: T.Any) -> bool:  #159 (line in Coconut source)
    _coconut_where_variants_0 = _variants(tp)  #161 (line in Coconut source)


    return bool(_coconut_where_variants_0) and not any((x._fields for x in _coconut_where_variants_0))  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_enum)  #159 (line in Coconut source)


def enumerate_(tp: T.Any) -> T.List[(_coconut.typing.Tuple[str, int])]:  #164 (line in Coconut source)
    """
    enumerate :: Finite a => Proxy a -> [(String, Int32)]
    """  #167 (line in Coconut source)
    _coconut_where_variants_1 = _variants(tp)  #175 (line in Coconut source)
    _coconut_where_naming_0 = _naming(tp)  #176 (line in Coconut source)


    return list(zip(((__coconut_none_coalesce_3__ if  #168 (line in Coconut source)
        (__coconut_none_coalesce_3__ := _coconut_where_naming_0.symbols) else [x.__name__ for x in _coconut_where_variants_1] if __coconut_none_coalesce_3__ is None else __coconut_none_coalesce_3__) if TYPE_CHECKING else [x.__name__ for x in _coconut_where_variants_1] if (__coconut_none_coalesce_3__ := _coconut_where_naming_0.symbols) is None else __coconut_none_coalesce_3__), ((__coconut_none_coalesce_4__ if  #169 (line in Coconut source)
        (__coconut_none_coalesce_4__ := _coconut_where_naming_0.values) else (  #170 (line in Coconut source)
            [fromProtoEnum(x()) for x in _coconut_where_variants_1] if (defines)(_coconut_where_variants_1[0], "__fromProtoEnum__")  #171 (line in Coconut source)
            else range(len(_coconut_where_variants_1))) if __coconut_none_coalesce_4__ is None else __coconut_none_coalesce_4__) if TYPE_CHECKING else  #172 (line in Coconut source)
            ([fromProtoEnum(x()) for x in _coconut_where_variants_1] if (defines)(_coconut_where_variants_1[0], "__fromProtoEnum__")  #171 (line in Coconut source)
            else range(len(_coconut_where_variants_1))) if  #172 (line in Coconut source)
        (__coconut_none_coalesce_4__ := _coconut_where_naming_0.values) is None else __coconut_none_coalesce_4__)))  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumerate_)  #164 (line in Coconut source)


@memoize(None)  #179 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
def _enum_values(tp: T.Any) -> (_coconut.typing.Tuple[T.Mapping[T.Any, int], T.Mapping[int, T.Any]]):  #180 (line in Coconut source)
    """An enum's numbers by its constructors, and its values by their numbers."""  #181 (line in Coconut source)
    _coconut_where_pairs_0 = [(con, n) for con, (_, n) in zip(_variants(tp), enumerate_(tp))]  #183 (line in Coconut source)


    return (dict(_coconut_where_pairs_0), {n: con() for con, n in reversed(_coconut_where_pairs_0)})  #182 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def enum_number(tp: T.Any, x: T.Any) -> int:  #186 (line in Coconut source)
        """The number of an enum's value, or of one that's only a number."""  #186 (line in Coconut source)

        if _coconut.isinstance(x, int):  #189 (line in Coconut source)
            _coconut_case_x_0 = x  #189 (line in Coconut source)
            return int(_coconut_case_x_0)  #189 (line in Coconut source)
        _coconut_case_tp_0 = tp  #190 (line in Coconut source)
        _coconut_case_x_1 = x  #190 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__fromProtoEnum__"):  #190 (line in Coconut source)
            return fromProtoEnum(_coconut_case_x_1)  #190 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #191 (line in Coconut source)
        return _enum_values(tp)[0][type(_coconut_case_x_2)]  #191 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'int'})  #186 (line in Coconut source)
    def enum_number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)
        """The number of an enum's value, or of one that's only a number."""  #186 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_0:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, int):  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)

                return int(x)  #189 (line in Coconut source)

        if not _coconut_match_check_0:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #190 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_match_check_0:  #190 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)
                if (defines)(x, "__fromProtoEnum__"):  #190 (line in Coconut source)

                    return _coconut_tail_call_of(fromProtoEnum)(x)  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_0 = False  #190 (line in Coconut source)

        if not _coconut_match_check_0:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #191 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _enum_values(tp)[0][type(x)]  #191 (line in Coconut source)



        if _coconut_match_check_0 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enum_number', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def enum_from(tp: T.Any, n: int) -> Maybe[T.Any]:  #194 (line in Coconut source)
        """An enum's value, if it has the number."""  #194 (line in Coconut source)

        _coconut_case_tp_1 = tp  #197 (line in Coconut source)
        if (defines)(_coconut_case_tp_1, "__toProtoEnumMay__"):  #197 (line in Coconut source)
            return toProtoEnumMay(_coconut_case_tp_1, n)  #197 (line in Coconut source)
        _coconut_case_tp_2 = _coconut_sentinel  #198 (line in Coconut source)
        _coconut_where_known_0 = _enum_values(_coconut_case_tp_2)[1]  #199 (line in Coconut source)


        # What fields are:


        return Just(_coconut_where_known_0[n]) if n in _coconut_where_known_0 else nothing  #198 (line in Coconut source)

else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 tp, n', {"tp": 'T.Any', "n": 'int', "return": 'Maybe[T.Any]'})  #194 (line in Coconut source)
    def enum_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """An enum's value, if it has the number."""  #194 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_1:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #197 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #197 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #197 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_6  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #197 (line in Coconut source)
                n = _coconut_match_set_name_n  #197 (line in Coconut source)
                if (defines)(tp, "__toProtoEnumMay__"):  #197 (line in Coconut source)

                    return _coconut_tail_call_of(toProtoEnumMay)(tp, n)  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    _coconut_match_check_1 = False  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #198 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #198 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #198 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #198 (line in Coconut source)
                n = _coconut_match_set_name_n  #198 (line in Coconut source)

                _coconut_where_known_0 = _enum_values(tp)[1]  #199 (line in Coconut source)





                if n in _coconut_where_known_0:  #198 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_coconut_where_known_0[n])  #198 (line in Coconut source)
                return nothing  #198 (line in Coconut source)


        if _coconut_match_check_1 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enum_from', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




class _coconut_union_Kind(_coconut.union_base):  #205 (line in Coconut source)
    """What a field has one or more of."""  #206 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    if TYPE_CHECKING:  #205 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Scalar], _coconut.typing.Type[EnumKind], _coconut.typing.Type[MessageKind], _coconut.typing.Type[WrapperKind], _coconut.typing.Type[TimestampKind], _coconut.typing.Type[DurationKind]], ...]]'  #205 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Kind]]'  #205 (line in Coconut source)
    else:  #205 (line in Coconut source)
        _coconut_union_variants = ('Scalar', 'EnumKind', 'MessageKind', 'WrapperKind', 'TimestampKind', 'DurationKind')  #205 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Kind = _coconut.class_named(_coconut_py_str('Kind'))(_coconut_union_Kind)  #205 (line in Coconut source)
class Scalar(_coconut_union_Kind, _coconut.NamedTuple("Scalar", [("prim", 'DotProtoPrimType'), ("cls", 'T.Any')]), _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('prim', 'cls')  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        prim: DotProtoPrimType  #207 (line in Coconut source)
        cls: T.Any  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prim, cls,) = _coconut.data_field_getters(2)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prim', 'cls'))  #207 (line in Coconut source)
class EnumKind(_coconut_union_Kind, _coconut.NamedTuple("EnumKind", [("tp", 'T.Any'), ("is_open", 'bool')]), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('tp', 'is_open')  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        tp: T.Any  #208 (line in Coconut source)
        is_open: bool  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, is_open,) = _coconut.data_field_getters(2)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'is_open'))  #208 (line in Coconut source)
class MessageKind(_coconut_union_Kind, _coconut.NamedTuple("MessageKind", [("tp", 'T.Any')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('tp',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        tp: T.Any  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp',))  #209 (line in Coconut source)
class WrapperKind(_coconut_union_Kind, _coconut.NamedTuple("WrapperKind", [("inner", 'Kind')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('inner',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        inner: Kind  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #210 (line in Coconut source)
class TimestampKind(_coconut_union_Kind, _coconut.collections.namedtuple("TimestampKind", ()), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ()  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)

class DurationKind(_coconut_union_Kind, _coconut.collections.namedtuple("DurationKind", ()), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ()  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)



if TYPE_CHECKING:  #205 (line in Coconut source)
    Kind: _coconut.typing.TypeAlias = Scalar | EnumKind | MessageKind | WrapperKind | TimestampKind | DurationKind  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    _coconut_union_Kind.__union_variants__ = (Scalar, EnumKind, MessageKind, WrapperKind, TimestampKind, DurationKind)  #205 (line in Coconut source)
    _coconut_union_Kind.__union__ = _coconut_union_Kind  #205 (line in Coconut source)
    Kind = _coconut_union_Kind  #205 (line in Coconut source)

class _coconut_union_Shape(_coconut.union_base):  #215 (line in Coconut source)
    """How many of them there are."""  #216 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[Perhaps], _coconut.typing.Type[Many], _coconut.typing.Type[Table], _coconut.typing.Type[Alternatives]], ...]]'  #215 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #215 (line in Coconut source)
    else:  #215 (line in Coconut source)
        _coconut_union_variants = ('One', 'Perhaps', 'Many', 'Table', 'Alternatives')  #215 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #215 (line in Coconut source)
class One(_coconut_union_Shape, _coconut.NamedTuple("One", [("kind", 'Kind')]), _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('kind',)  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        kind: Kind  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind,) = _coconut.data_field_getters(1)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind',))  #217 (line in Coconut source)
class Perhaps(_coconut_union_Shape, _coconut.NamedTuple("Perhaps", [("kind", 'Kind'), ("wraps", 'bool')]), _coconut.union_variant):  #218 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('kind', 'wraps')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        kind: Kind  #218 (line in Coconut source)
        wraps: bool  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, wraps,) = _coconut.data_field_getters(2)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'wraps'))  #218 (line in Coconut source)
class Many(_coconut_union_Shape, _coconut.NamedTuple("Many", [("kind", 'Kind'), ("packed", 'bool'), ("back", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('kind', 'packed', 'back')  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        kind: Kind  #219 (line in Coconut source)
        packed: bool  #219 (line in Coconut source)
        back: _coconut.typing.Callable[[T.Any], T.Any]  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, packed, back,) = _coconut.data_field_getters(3)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'packed', 'back'))  #219 (line in Coconut source)
class Table(_coconut_union_Shape, _coconut.NamedTuple("Table", [("key", 'Kind'), ("value", 'Kind')]), _coconut.union_variant):  #220 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('key', 'value')  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        key: Kind  #220 (line in Coconut source)
        value: Kind  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #220 (line in Coconut source)
class Alternatives(_coconut_union_Shape, _coconut.NamedTuple("Alternatives", [("options", 'T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...]'), ("wraps", 'bool')]), _coconut.union_variant):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('options', 'wraps')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        options: T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...]  #221 (line in Coconut source)
        wraps: bool  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, wraps,) = _coconut.data_field_getters(2)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'wraps'))  #221 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = One | Perhaps | Many | Table | Alternatives  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (One, Perhaps, Many, Table, Alternatives)  #215 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #215 (line in Coconut source)
    Shape = _coconut_union_Shape  #215 (line in Coconut source)

class Spec(_coconut.NamedTuple("Spec", [("attribute", 'str'), ("name", 'str'), ("number", 'FieldNumber'), ("shape", 'Shape'), ("info", 'ProtoField')])):  #224 (line in Coconut source)
    """One of a message's fields."""  #231 (line in Coconut source)


    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('attribute', 'name', 'number', 'shape', 'info')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        attribute: str  #224 (line in Coconut source)
        name: str  #224 (line in Coconut source)
        number: FieldNumber  #224 (line in Coconut source)
        shape: Shape  #224 (line in Coconut source)
        info: ProtoField  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attribute, name, number, shape, info,) = _coconut.data_field_getters(5)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attribute', 'name', 'number', 'shape', 'info'))  #224 (line in Coconut source)

def _split(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Tuple[T.Any, ...]]):  #234 (line in Coconut source)
    """A type, and everything that T.Annotated adds to it, also inside of an alias."""  #235 (line in Coconut source)
    bare = unalias(tp, True)  #236 (line in Coconut source)
    extras = getattr(bare, "__metadata__", ())  #237 (line in Coconut source)
    if not extras:  #238 (line in Coconut source)
        return bare, ()  #239 (line in Coconut source)
    inner, more = _split(bare.__origin__)  #240 (line in Coconut source)
    return inner, (*extras, *more)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #234 (line in Coconut source)


_CLASSES: T.Dict[T.Any, DotProtoPrimType] = {  #244 (line in Coconut source)
    bool: Bool(),  #245 (line in Coconut source)
    int: Int64(),  #246 (line in Coconut source)
    float: Double(),  #247 (line in Coconut source)
    str: String(),  #248 (line in Coconut source)
    bytes: Bytes(),  #249 (line in Coconut source)
    _Int.Int32: Int32(),  #250 (line in Coconut source)
    _Int.Int64: Int64(),  #251 (line in Coconut source)
    _Word.Word32: UInt32(),  #252 (line in Coconut source)
    _Word.Word64: UInt64()}  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)
_NONE: T.Tuple[T.Any, ...] = (None, type(None))  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)


def is_a(tp: T.Any, cls: T.Any) -> bool:  #258 (line in Coconut source)
    """Whether it's a class, and one of some kind."""  #259 (line in Coconut source)
    return (_coconut.isinstance)(tp, type) and (issubclass)(tp, cls)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_a)  #258 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _kind_of(tp: T.Any, outer: T.Tuple[T.Any, ...]=()) -> Kind:  #263 (line in Coconut source)
    """What one value of a field is."""  #264 (line in Coconut source)
    while True:  #263 (line in Coconut source)
        bare, inner = _split(tp)  #265 (line in Coconut source)
        extras = (*outer, *inner)  #266 (line in Coconut source)
        origin, args = type_parts(bare)  #267 (line in Coconut source)
        wrapped = any(((isinstance)(x, Wrapper) for x in extras))  #268 (line in Coconut source)
        if wrapped and origin is T.Union:  # (as in `StringValue[]`, where there's no None)  #269 (line in Coconut source)
            try:  #270 (line in Coconut source)
                _coconut_tre_check_0 = _kind_of is _coconut_recursive_func_0  #270 (line in Coconut source)
            except _coconut.NameError:  #270 (line in Coconut source)
                _coconut_tre_check_0 = False  #270 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #270 (line in Coconut source)
                (tp, outer,) = ([arg for arg in args if arg not in _NONE][0], extras,)  #270 (line in Coconut source)
                continue  #270 (line in Coconut source)
            else:  #270 (line in Coconut source)
                return _coconut_tail_call_of(_kind_of)([arg for arg in args if arg not in _NONE][0], extras)  #270 (line in Coconut source)

        prims = [x for x in extras if (isinstance)(x, DotProtoPrimType)]  #271 (line in Coconut source)
        plain = T.cast(Kind, (  #272 (line in Coconut source)
            Scalar(prims[0], origin) if prims  #273 (line in Coconut source)
            else Scalar(_CLASSES[origin], origin) if origin in _CLASSES  #274 (line in Coconut source)
            else TimestampKind() if origin is UTCTime  #275 (line in Coconut source)
            else DurationKind() if origin is NominalDiffTime  #276 (line in Coconut source)
            else EnumKind(origin, False) if is_enum(origin)  #277 (line in Coconut source)
            else _open_enum(args) if origin is T.Union  #278 (line in Coconut source)
            else MessageKind(bare) if _is_message(origin)  #279 (line in Coconut source)
            else noInstance("MessageField", origin)))  #280 (line in Coconut source)
        return WrapperKind(plain) if wrapped else plain  #282 (line in Coconut source)
        return None  #263 (line in Coconut source)


_coconut_recursive_func_0 = _kind_of  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_of)  #263 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _is_message(origin: T.Any) -> bool:  #285 (line in Coconut source)
    if TYPE_CHECKING:  #286 (line in Coconut source)
        return (_coconut.isinstance)(origin, type) and (  #286 (line in Coconut source)
            (defines)(origin, "__decodeMessage__") or (hasattr)(origin, "_fields") or  #287 (line in Coconut source)
            (hasattr)(origin, "__dataclass_fields__"))  #288 (line in Coconut source)
    else:  #286 (line in Coconut source)
        _coconut_tail_operand_0 = (_coconut.isinstance)(origin, type)  #286 (line in Coconut source)
        if not _coconut_tail_operand_0:  #287 (line in Coconut source)
            return _coconut_tail_operand_0  #287 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(origin, "__decodeMessage__")  #287 (line in Coconut source)
        if _coconut_tail_operand_0:  #287 (line in Coconut source)
            return _coconut_tail_operand_0  #287 (line in Coconut source)
        _coconut_tail_operand_0 = (hasattr)(origin, "_fields")  #287 (line in Coconut source)
        if _coconut_tail_operand_0:  #288 (line in Coconut source)
            return _coconut_tail_operand_0  #288 (line in Coconut source)
        return _coconut_tail_call_of((hasattr))(origin, "__dataclass_fields__")  #288 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_message)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _open_enum(args: _coconut.typing.Sequence[T.Any]) -> Kind:  #292 (line in Coconut source)
    _coconut_where_enums_0 = [arg for arg in args if is_enum(arg)]  #296 (line in Coconut source)


    if len(_coconut_where_enums_0) == 1 and len(args) == 2 and int in args:  #293 (line in Coconut source)
        return EnumKind(_coconut_where_enums_0[0], True)  #293 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("MessageField", T.Union)  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_enum)  #292 (line in Coconut source)


def _is_oneof(origin: T.Any) -> bool:  #299 (line in Coconut source)
    """Whether it's a union whose constructors have a field each."""  #300 (line in Coconut source)
    _coconut_where_variants_2 = _variants(origin)  #304 (line in Coconut source)


    return bool(_coconut_where_variants_2) and _union_of(origin) in (None, origin) and all(  #301 (line in Coconut source)
        (len(x._fields) == 1 for x in _coconut_where_variants_2))  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_oneof)  #299 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def _shape(number: int, tp: T.Any, outer: T.Tuple[T.Any, ...]=()) -> Shape:  #307 (line in Coconut source)
    """What a field is, from its type."""  #308 (line in Coconut source)
    bare, inner = _split(tp)  #309 (line in Coconut source)
    extras = (*outer, *inner)  #310 (line in Coconut source)
    origin, args = type_parts(bare)  #311 (line in Coconut source)
    infos = [x for x in extras if (isinstance)(x, ProtoField)]  #312 (line in Coconut source)
    if origin is T.Union and any((arg in _NONE for arg in args)):  #313 (line in Coconut source)
        rest = [arg for arg in args if arg not in _NONE]  #314 (line in Coconut source)
        return _coconut_tail_call_of(_optional)(  #315 (line in Coconut source)
            number, rest[0] if len(rest) == 1 else T.Union[tuple(rest)], extras, False)  #316 (line in Coconut source)
    if origin in (Maybe, Just):  #318 (line in Coconut source)
        return _coconut_tail_call_of(_optional)(number, args[0], extras, True)  #319 (line in Coconut source)
    if _is_oneof(origin):  #320 (line in Coconut source)
        return Alternatives(_alternatives(number, origin), False)  #321 (line in Coconut source)
    if (is_a)(origin, _abc.Mapping):  #322 (line in Coconut source)
        return Table(_kind_of(args[0]), _kind_of(args[1]))  #323 (line in Coconut source)
    if _is_repeated(origin):  #324 (line in Coconut source)
        kind = _kind_of(args[0] if args else T.Any, tuple(  #325 (line in Coconut source)
            (x for x in extras if (isinstance)(x, DotProtoPrimType))))  #326 (line in Coconut source)
        given = infos[0].packed if infos else None  #328 (line in Coconut source)
        return Many(  #329 (line in Coconut source)
            kind,  #330 (line in Coconut source)
            _can_pack(kind) and ((True if given is None else given)),  #331 (line in Coconut source)
            origin if origin in (tuple, frozenset) else list)  #332 (line in Coconut source)
    return One(_kind_of(bare, extras))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shape)  #307 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _optional(  #337 (line in Coconut source)
    number: int,  #338 (line in Coconut source)
    tp: T.Any,  #339 (line in Coconut source)
    extras: T.Tuple[T.Any, ...],  #340 (line in Coconut source)
    wraps: bool  #341 (line in Coconut source)
    ) -> Shape:  #342 (line in Coconut source)
    _coconut_case_match_to_0 = _shape(number, tp, extras)  #343 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #344 (line in Coconut source)
    if TYPE_CHECKING:  #344 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #344 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut.unmatched  #344 (line in Coconut source)
        kind = _coconut.unmatched  #344 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, One):  #344 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is One and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, One, 'One', 1)  #344 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #344 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut_match_temp_9[0]  #344 (line in Coconut source)
            _coconut_case_match_check_0 = True  #344 (line in Coconut source)
    if _coconut_case_match_check_0:  #344 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #344 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #344 (line in Coconut source)
        return Perhaps(kind, wraps)  #344 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #345 (line in Coconut source)
            _coconut_match_set_name_options = _coconut.unmatched  #345 (line in Coconut source)
            options = _coconut.unmatched  #345 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Alternatives):  #345 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Alternatives and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Alternatives, 'Alternatives', 2)  #345 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #345 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_10[0]  #345 (line in Coconut source)
                _coconut_case_match_check_0 = True  #345 (line in Coconut source)
        if _coconut_case_match_check_0:  #345 (line in Coconut source)
            options = _coconut_match_set_name_options  #345 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #345 (line in Coconut source)
            return Alternatives(options, wraps)  #345 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("MessageField", tp)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #337 (line in Coconut source)


def _is_repeated(origin: T.Any) -> bool:  #349 (line in Coconut source)
    return (is_a)(origin, _abc.Iterable) and (  #350 (line in Coconut source)
        not (_coconut.issubclass)(origin, (str, bytes))  #351 (line in Coconut source)
        and (origin is tuple or not (hasattr)(origin, "_fields")))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_repeated)  #349 (line in Coconut source)


if TYPE_CHECKING:  #356 (line in Coconut source)
    def _can_pack(kind: Kind) -> bool:  #356 (line in Coconut source)

        if _coconut.isinstance(kind, Scalar):  #358 (line in Coconut source)
            prim = kind.prim  #358 (line in Coconut source)
            return not (isinstance)(prim, (String, Bytes))  #358 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #359 (line in Coconut source)
            return True  #359 (line in Coconut source)
        return False  #360 (line in Coconut source)


else:  #356 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'Kind', "return": 'bool'})  #356 (line in Coconut source)
    def _can_pack(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #356 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
        if not _coconut_match_check_2:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Scalar):  #358 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Scalar and _coconut.len(_coconut_match_temp_11) == 2 else _coconut_match_data_fields(_coconut_match_temp_11, Scalar, 'Scalar', 2)  #358 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #358 (line in Coconut source)
                        _coconut_match_set_name_prim = _coconut_match_temp_12[0]  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_2 = True  #358 (line in Coconut source)
            if _coconut_match_check_2:  #358 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #358 (line in Coconut source)

                return not (isinstance)(prim, (String, Bytes))  #358 (line in Coconut source)

        if not _coconut_match_check_2:  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EnumKind):  #359 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is EnumKind and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, EnumKind, 'EnumKind', 2)  #359 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_2 = True  #359 (line in Coconut source)
            if _coconut_match_check_2:  #359 (line in Coconut source)

                return True  #359 (line in Coconut source)

        if not _coconut_match_check_2:  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_2 = True  #360 (line in Coconut source)
            if _coconut_match_check_2:  #360 (line in Coconut source)

                return False  #360 (line in Coconut source)



        if _coconut_match_check_2 is False:  #356 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _can_pack', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)




def _alternatives(number: int, union_of: T.Any) -> T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...]:  #363 (line in Coconut source)
    _coconut_where_cons_0 = _variants(union_of)  #365 (line in Coconut source)
    _coconut_where_numbers_0 = _numbered(number, [_info(_only_type(con, union_of)) for con in _coconut_where_cons_0])  #366 (line in Coconut source)
    _coconut_where_specs_0 = [  #367 (line in Coconut source)
        (con, _spec(con._fields[0], n, _only_type(con, union_of)))  #368 (line in Coconut source)
        for con, n in zip(_coconut_where_cons_0, _coconut_where_numbers_0)]  #369 (line in Coconut source)


    return tuple(_coconut_where_specs_0)  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternatives)  #363 (line in Coconut source)


def _only_type(con: T.Any, union_of: T.Any) -> T.Any:  #373 (line in Coconut source)
    """The type of a constructor's field."""  #374 (line in Coconut source)
    return next(iter(field_types(con, (), union_of, annotated=True).values()))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_type)  #373 (line in Coconut source)


def _info(tp: T.Any) -> ProtoField:  #378 (line in Coconut source)
    return ([x for x in _split(tp)[1] if (isinstance)(x, ProtoField)] or [ProtoField(),])[0]  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_info)  #378 (line in Coconut source)


def _numbered(start: int, infos: _coconut.typing.Sequence[ProtoField]) -> T.List[int]:  #382 (line in Coconut source)
    """The fields' numbers, which go on from the last one that's given."""  #383 (line in Coconut source)
    return list(scan(lambda n, info: ((__coconut_none_coalesce_5__ if (__coconut_none_coalesce_5__ := info.number) else n + 1 if __coconut_none_coalesce_5__ is None else __coconut_none_coalesce_5__) if TYPE_CHECKING else n + 1 if (__coconut_none_coalesce_5__ := info.number) is None else __coconut_none_coalesce_5__), infos, start - 1))[1:]  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #382 (line in Coconut source)


def _spec(attribute: str, number: int, tp: T.Any) -> Spec:  #387 (line in Coconut source)
    _coconut_where_info_0 = _info(tp)  #389 (line in Coconut source)


    return Spec(attribute, (attribute if (__coconut_none_coalesce_6__ := _coconut_where_info_0.name) is None else __coconut_none_coalesce_6__), number, _shape(number, tp), _coconut_where_info_0)  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spec)  #387 (line in Coconut source)


@memoize(None)  #392 (line in Coconut source)
@_coconut_lazy_annotated  #393 (line in Coconut source)
def specs_of(tp: T.Any) -> T.List[Spec]:  #393 (line in Coconut source)
    """A message's fields."""  #394 (line in Coconut source)
    origin, args = type_parts(tp)  #395 (line in Coconut source)
    fields = field_types(origin, args, annotated=True) if origin._fields else {}  #396 (line in Coconut source)

    def go_on(before: (_coconut.typing.Tuple[int, _coconut.typing.Optional[Spec]]), field: (_coconut.typing.Tuple[str, T.Any])) -> (_coconut.typing.Tuple[int, _coconut.typing.Optional[Spec]]):  #398 (line in Coconut source)
        """A field, and the number that's next."""  #399 (line in Coconut source)
        attribute, field_type = field  #400 (line in Coconut source)
        spec = _spec(attribute, (before[0] if (__coconut_none_coalesce_7__ := _info(field_type).number) is None else __coconut_none_coalesce_7__), field_type)  #401 (line in Coconut source)
        last = max(  #402 (line in Coconut source)
            (x.number for _, x in spec.shape.options)  #403 (line in Coconut source)
            if (_coconut.isinstance)(spec.shape, Alternatives) else (spec.number,))  #404 (line in Coconut source)
        return last + 1, spec  #406 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go_on, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "Spec": lambda: Spec, "str": lambda: str, "T": lambda: T})  #398 (line in Coconut source)


    return [  #408 (line in Coconut source)
        spec for _, spec in scan(go_on, fields.items(), (1, None)) if spec is not None]  #409 (line in Coconut source)


# Defaults:



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def def_(tp: TypeForm[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #416 (line in Coconut source)
    """
    def :: HasDefault a => a
    -- what a field is if it wasn't sent: 0, "", None, [], or a message of those
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(default_of)(_shape(1, tp))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(def_)  #416 (line in Coconut source)


if TYPE_CHECKING:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def default_of(shape: Shape) -> T.Any:  #424 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #424 (line in Coconut source)
            if _coconut.isinstance(shape, One) or _coconut.isinstance(shape, Perhaps) or _coconut.isinstance(shape, Many) or _coconut.isinstance(shape, Table) or _coconut.isinstance(shape, Alternatives):  #424 (line in Coconut source)
                pass  #424 (line in Coconut source)
            else:  #424 (line in Coconut source)
                _coconut.match_must_be_total(shape)  #424 (line in Coconut source)
        if _coconut.isinstance(shape, One):  #426 (line in Coconut source)
            kind = shape.kind  #426 (line in Coconut source)
            return default_value(kind)  #426 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps):  #427 (line in Coconut source)
            _coconut_case_wraps_0 = shape.wraps  #427 (line in Coconut source)
            return nothing if _coconut_case_wraps_0 else None  #427 (line in Coconut source)
        if _coconut.isinstance(shape, Many):  #428 (line in Coconut source)
            back = shape.back  #428 (line in Coconut source)
            return back(())  #428 (line in Coconut source)
        if _coconut.isinstance(shape, Table):  #429 (line in Coconut source)
            return frozendict()  #429 (line in Coconut source)
        if _coconut.isinstance(shape, Alternatives):  #430 (line in Coconut source)
            _coconut_case_wraps_1 = shape.wraps  #430 (line in Coconut source)
            return nothing if _coconut_case_wraps_1 else None  #430 (line in Coconut source)


        raise _coconut.NotImplementedError  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('1 shape', {"shape": 'Shape', "return": 'T.Any'})  #424 (line in Coconut source)
    def default_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #424 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        if not _coconut_match_check_3:  #426 (line in Coconut source)
            if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, One):  #426 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is One and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, One, 'One', 1)  #426 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #426 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_16[0]  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_3 = True  #426 (line in Coconut source)
            if _coconut_match_check_3:  #426 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #426 (line in Coconut source)

                return _coconut_tail_call_of(default_value)(kind)  #426 (line in Coconut source)

        if not _coconut_match_check_3:  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Perhaps):  #427 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Perhaps and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Perhaps, 'Perhaps', 2)  #427 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_wraps = _coconut_match_temp_18[1]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_3 = True  #427 (line in Coconut source)
            if _coconut_match_check_3:  #427 (line in Coconut source)
                wraps = _coconut_match_set_name_wraps  #427 (line in Coconut source)

                return nothing if wraps else None  #427 (line in Coconut source)

        if not _coconut_match_check_3:  #428 (line in Coconut source)
            if _coconut_match_args_len == 1:  #428 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Many):  #428 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Many and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, Many, 'Many', 3)  #428 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_20[2]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_3 = True  #428 (line in Coconut source)
            if _coconut_match_check_3:  #428 (line in Coconut source)
                back = _coconut_match_set_name_back  #428 (line in Coconut source)

                return _coconut_tail_call_of(back)(())  #428 (line in Coconut source)

        if not _coconut_match_check_3:  #429 (line in Coconut source)
            if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Table):  #429 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Table and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Table, 'Table', 2)  #429 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_3 = True  #429 (line in Coconut source)
            if _coconut_match_check_3:  #429 (line in Coconut source)

                return _coconut_tail_call_of(frozendict)()  #429 (line in Coconut source)

        if not _coconut_match_check_3:  #430 (line in Coconut source)
            if _coconut_match_args_len == 1:  #430 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Alternatives):  #430 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Alternatives and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Alternatives, 'Alternatives', 2)  #430 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #430 (line in Coconut source)
                        _coconut_match_set_name_wraps = _coconut_match_temp_24[1]  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_3 = True  #430 (line in Coconut source)
            if _coconut_match_check_3:  #430 (line in Coconut source)
                wraps = _coconut_match_set_name_wraps  #430 (line in Coconut source)

                return nothing if wraps else None  #430 (line in Coconut source)



        if _coconut_match_check_3 is False:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def default_of', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)




if TYPE_CHECKING:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def default_value(kind: Kind) -> T.Any:  #433 (line in Coconut source)
        """The default of one value."""  #433 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #433 (line in Coconut source)
            if _coconut.isinstance(kind, Scalar) or _coconut.isinstance(kind, EnumKind) or _coconut.isinstance(kind, MessageKind) or _coconut.isinstance(kind, WrapperKind) or _coconut.isinstance(kind, TimestampKind) or _coconut.isinstance(kind, DurationKind):  #433 (line in Coconut source)
                pass  #433 (line in Coconut source)
            else:  #433 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #433 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #436 (line in Coconut source)
            cls = kind.cls  #436 (line in Coconut source)
            return cls()  #436 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #437 (line in Coconut source)
            _coconut_case_tp_3 = kind.tp  #437 (line in Coconut source)
            is_open = kind.is_open  #437 (line in Coconut source)
            _coconut_case_match_to_1 = enum_from(_coconut_case_tp_3, 0)  #438 (line in Coconut source)
            if not TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_sentinel  #439 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #439 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #439 (line in Coconut source)
                x = _coconut.unmatched  #439 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #439 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
                if _coconut_match_temp_26 is not None:  #439 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26[0]  #439 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #439 (line in Coconut source)
            if _coconut_case_match_check_1:  #439 (line in Coconut source)
                x = _coconut_match_set_name_x  #439 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #439 (line in Coconut source)
                return x  #439 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #440 (line in Coconut source)
                if TYPE_CHECKING:  #440 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #440 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #440 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #440 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #440 (line in Coconut source)
                if _coconut_case_match_check_1 and not (is_open):  #440 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #440 (line in Coconut source)

                if _coconut_case_match_check_1 is True:  #440 (line in Coconut source)
                    if TYPE_CHECKING:  #440 (line in Coconut source)
                        assert is_open  #440 (line in Coconut source)
                    return 0  #440 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #441 (line in Coconut source)
                if TYPE_CHECKING:  #441 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #441 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_case_match_to_1 or _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #441 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #441 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #441 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #441 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #441 (line in Coconut source)
                    return _variants(_coconut_case_tp_3)[0]()  #441 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #438 (line in Coconut source)
                if TYPE_CHECKING:  #438 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #438 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #438 (line in Coconut source)
                        _coconut.match_already_handled()  #438 (line in Coconut source)
                    else:  #438 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #438 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #438 (line in Coconut source)

            raise _coconut_MatchError('match enum_from(tp, 0):', _coconut_case_match_to_1)  #438 (line in Coconut source)

        if _coconut.isinstance(kind, MessageKind):  #442 (line in Coconut source)
            _coconut_case_tp_4 = kind.tp  #442 (line in Coconut source)
            return _message_from(_coconut_case_tp_4, [])  #442 (line in Coconut source)
        if _coconut.isinstance(kind, WrapperKind):  #443 (line in Coconut source)
            inner = kind.inner  #443 (line in Coconut source)
            return default_value(inner)  #443 (line in Coconut source)
        if _coconut.isinstance(kind, TimestampKind):  #444 (line in Coconut source)
            return posixSecondsToUTCTime(NominalDiffTime(0))  #444 (line in Coconut source)
        if _coconut.isinstance(kind, DurationKind):  #445 (line in Coconut source)
            return NominalDiffTime(0)  #445 (line in Coconut source)


        raise _coconut.NotImplementedError  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'Kind', "return": 'T.Any'})  #433 (line in Coconut source)
    def default_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
        """The default of one value."""  #433 (line in Coconut source)
        while True:  #433 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #433 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
            if not _coconut_match_check_4:  #436 (line in Coconut source)
                if _coconut_match_args_len == 1:  #436 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #436 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Scalar):  #436 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Scalar and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, Scalar, 'Scalar', 2)  #436 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #436 (line in Coconut source)
                            _coconut_match_set_name_cls = _coconut_match_temp_29[1]  #436 (line in Coconut source)
                            if not _coconut_match_kwargs:  #436 (line in Coconut source)
                                _coconut_match_check_4 = True  #436 (line in Coconut source)
                if _coconut_match_check_4:  #436 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #436 (line in Coconut source)

                    return _coconut_tail_call_of(cls)()  #436 (line in Coconut source)

            if not _coconut_match_check_4:  #437 (line in Coconut source)
                if _coconut_match_args_len == 1:  #437 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #437 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, EnumKind):  #437 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is EnumKind and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, EnumKind, 'EnumKind', 2)  #437 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #437 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_31[0]  #437 (line in Coconut source)
                            _coconut_match_set_name_is_open = _coconut_match_temp_31[1]  #437 (line in Coconut source)
                            if not _coconut_match_kwargs:  #437 (line in Coconut source)
                                _coconut_match_check_4 = True  #437 (line in Coconut source)
                if _coconut_match_check_4:  #437 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #437 (line in Coconut source)
                    is_open = _coconut_match_set_name_is_open  #437 (line in Coconut source)

                    _coconut_case_match_to_1 = enum_from(tp, 0)  #438 (line in Coconut source)
                    if not TYPE_CHECKING:  #439 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_sentinel  #439 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #439 (line in Coconut source)
                    if TYPE_CHECKING:  #439 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #439 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #439 (line in Coconut source)
                        x = _coconut.unmatched  #439 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #439 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #439 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #439 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #439 (line in Coconut source)
                    if _coconut_case_match_check_1:  #439 (line in Coconut source)
                        x = _coconut_match_set_name_x  #439 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #439 (line in Coconut source)
                        return x  #439 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #440 (line in Coconut source)
                        if TYPE_CHECKING:  #440 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #440 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #440 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #440 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #440 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #440 (line in Coconut source)
                        if _coconut_case_match_check_1 and not (is_open):  #440 (line in Coconut source)
                            _coconut_case_match_check_1 = False  #440 (line in Coconut source)

                        if _coconut_case_match_check_1 is True:  #440 (line in Coconut source)
                            if TYPE_CHECKING:  #440 (line in Coconut source)
                                assert is_open  #440 (line in Coconut source)
                            return 0  #440 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #441 (line in Coconut source)
                        if TYPE_CHECKING:  #441 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #441 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_case_match_to_1 or _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #441 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #441 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #441 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #441 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #441 (line in Coconut source)
                            return _coconut_tail_call_of(_variants(tp)[0])()  #441 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #438 (line in Coconut source)
                        if TYPE_CHECKING:  #438 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #438 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #438 (line in Coconut source)
                                _coconut.match_already_handled()  #438 (line in Coconut source)
                            else:  #438 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_1)  #438 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_1)  #438 (line in Coconut source)

                    raise _coconut_MatchError('match enum_from(tp, 0):', _coconut_case_match_to_1)  #438 (line in Coconut source)


            if not _coconut_match_check_4:  #442 (line in Coconut source)
                if _coconut_match_args_len == 1:  #442 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #442 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, MessageKind):  #442 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is MessageKind and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, MessageKind, 'MessageKind', 1)  #442 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #442 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_33[0]  #442 (line in Coconut source)
                            if not _coconut_match_kwargs:  #442 (line in Coconut source)
                                _coconut_match_check_4 = True  #442 (line in Coconut source)
                if _coconut_match_check_4:  #442 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #442 (line in Coconut source)

                    return _coconut_tail_call_of(_message_from)(tp, [])  #442 (line in Coconut source)

            if not _coconut_match_check_4:  #443 (line in Coconut source)
                if _coconut_match_args_len == 1:  #443 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #443 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, WrapperKind):  #443 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is WrapperKind and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, WrapperKind, 'WrapperKind', 1)  #443 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #443 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_35[0]  #443 (line in Coconut source)
                            if not _coconut_match_kwargs:  #443 (line in Coconut source)
                                _coconut_match_check_4 = True  #443 (line in Coconut source)
                if _coconut_match_check_4:  #443 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #443 (line in Coconut source)

                    try:  #443 (line in Coconut source)
                        _coconut_tre_check_0 = default_value is _coconut_recursive_func_1  #443 (line in Coconut source)
                    except _coconut.NameError:  #443 (line in Coconut source)
                        _coconut_tre_check_0 = False  #443 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #443 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (inner,), {}  #443 (line in Coconut source)
                        continue  #443 (line in Coconut source)
                    else:  #443 (line in Coconut source)
                        return _coconut_tail_call_of(default_value)(inner)  #443 (line in Coconut source)


            if not _coconut_match_check_4:  #444 (line in Coconut source)
                if _coconut_match_args_len == 1:  #444 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #444 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_36, TimestampKind):  #444 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is TimestampKind and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, TimestampKind, 'TimestampKind', 0)  #444 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #444 (line in Coconut source)
                            if not _coconut_match_kwargs:  #444 (line in Coconut source)
                                _coconut_match_check_4 = True  #444 (line in Coconut source)
                if _coconut_match_check_4:  #444 (line in Coconut source)

                    return _coconut_tail_call_of(posixSecondsToUTCTime)(NominalDiffTime(0))  #444 (line in Coconut source)

            if not _coconut_match_check_4:  #445 (line in Coconut source)
                if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #445 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, DurationKind):  #445 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is DurationKind and _coconut.len(_coconut_match_temp_38) == 0 else _coconut_match_data_fields(_coconut_match_temp_38, DurationKind, 'DurationKind', 0)  #445 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #445 (line in Coconut source)
                            if not _coconut_match_kwargs:  #445 (line in Coconut source)
                                _coconut_match_check_4 = True  #445 (line in Coconut source)
                if _coconut_match_check_4:  #445 (line in Coconut source)

                    return _coconut_tail_call_of(NominalDiffTime)(0)  #445 (line in Coconut source)



            if _coconut_match_check_4 is False:  #433 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def default_value', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
            return None  #433 (line in Coconut source)

    _coconut_recursive_func_1 = default_value  #433 (line in Coconut source)



@_coconut_tco  #448 (line in Coconut source)
def isDefault(x: T.Any) -> bool:  #448 (line in Coconut source)
    """
    isDefault :: HasDefault a => a -> Bool
    """  #451 (line in Coconut source)
    if (_coconut.isinstance)(x, (float, int)):  #452 (line in Coconut source)
        return _coconut_tail_call_of(_is_zero)(x)  #452 (line in Coconut source)
    return x == def_(type(x))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDefault)  #448 (line in Coconut source)


def _is_zero(x: T.Any) -> bool:  #455 (line in Coconut source)
    """Whether it's 0 or False, and not -0.0."""  #456 (line in Coconut source)
    return not x and not ((_coconut.isinstance)(x, float) and _copysign(1, x) < 0)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_zero)  #455 (line in Coconut source)


if TYPE_CHECKING:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def omitted(kind: Kind, x: T.Any) -> bool:  #460 (line in Coconut source)
        """Whether a value isn't written, because it's its field's default."""  #460 (line in Coconut source)

        _coconut_case_item_0 = x  #463 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar) and _coconut.bool():  #463 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #463 (line in Coconut source)
            return _is_zero(_coconut_case_x_3)  #463 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #464 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #464 (line in Coconut source)
            return not _coconut_case_x_4  #464 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #465 (line in Coconut source)
            tp = kind.tp  #465 (line in Coconut source)
            return enum_number(tp, x) == 0  #465 (line in Coconut source)
        return False  #466 (line in Coconut source)


# Writing:


else:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    @_coconut_match_params('1 kind, x', {"kind": 'Kind', "x": 'T.Any', "return": 'bool'})  #460 (line in Coconut source)
    def omitted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)
        """Whether a value isn't written, because it's its field's default."""  #460 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #460 (line in Coconut source)
        if not _coconut_match_check_5:  #463 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #463 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #463 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #463 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #463 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, Scalar):  #463 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is Scalar and _coconut.len(_coconut_match_temp_40) == 2 else _coconut_match_data_fields(_coconut_match_temp_40, Scalar, 'Scalar', 2)  #463 (line in Coconut source)
                    if (_coconut_match_temp_42 is not None) and ((_coconut.isinstance)(_coconut_match_temp_41, (int, float))):  #463 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41  #463 (line in Coconut source)
                        if not _coconut_match_kwargs:  #463 (line in Coconut source)
                            _coconut_match_check_5 = True  #463 (line in Coconut source)
            if _coconut_match_check_5:  #463 (line in Coconut source)
                x = _coconut_match_set_name_x  #463 (line in Coconut source)

                return _coconut_tail_call_of(_is_zero)(x)  #463 (line in Coconut source)

        if not _coconut_match_check_5:  #464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #464 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #464 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #464 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #464 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Scalar):  #464 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Scalar and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Scalar, 'Scalar', 2)  #464 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #464 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #464 (line in Coconut source)
                        if not _coconut_match_kwargs:  #464 (line in Coconut source)
                            _coconut_match_check_5 = True  #464 (line in Coconut source)
            if _coconut_match_check_5:  #464 (line in Coconut source)
                x = _coconut_match_set_name_x  #464 (line in Coconut source)

                return not x  #464 (line in Coconut source)

        if not _coconut_match_check_5:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #465 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, EnumKind):  #465 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is EnumKind and _coconut.len(_coconut_match_temp_46) == 2 else _coconut_match_data_fields(_coconut_match_temp_46, EnumKind, 'EnumKind', 2)  #465 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_47  #465 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #465 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[0]  #465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #465 (line in Coconut source)
                            _coconut_match_check_5 = True  #465 (line in Coconut source)
            if _coconut_match_check_5:  #465 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #465 (line in Coconut source)
                x = _coconut_match_set_name_x  #465 (line in Coconut source)

                return enum_number(tp, x) == 0  #465 (line in Coconut source)

        if not _coconut_match_check_5:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 2:  #466 (line in Coconut source)
                if not _coconut_match_kwargs:  #466 (line in Coconut source)
                    _coconut_match_check_5 = True  #466 (line in Coconut source)
            if _coconut_match_check_5:  #466 (line in Coconut source)

                return False  #466 (line in Coconut source)






        if _coconut_match_check_5 is False:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def omitted', _coconut_match_args, _coconut_match_kwargs)  #460 (line in Coconut source)




_KIND_OF_VALUE: T.Dict[type, WireType] = {  #472 (line in Coconut source)
    Fixed32: "Fixed32", SFixed32: "Fixed32", Float: "Fixed32",  #473 (line in Coconut source)
    Fixed64: "Fixed64", SFixed64: "Fixed64", Double: "Fixed64",  #474 (line in Coconut source)
    String: "LengthDelimited", Bytes: "LengthDelimited"}  #475 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #472 (line in Coconut source)
_LAYOUTS: T.Dict[type, str] = {  #477 (line in Coconut source)
    Fixed32: "<I",  #478 (line in Coconut source)
    SFixed32: "<i",  #479 (line in Coconut source)
    Float: "<f",  #480 (line in Coconut source)
    Fixed64: "<Q",  #481 (line in Coconut source)
    SFixed64: "<q",  #482 (line in Coconut source)
    Double: "<d"}  #483 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #477 (line in Coconut source)
# (how many bits each has, and whether there's a sign)
INTEGERS: T.Dict[type, (_coconut.typing.Tuple[int, bool])] = {  #486 (line in Coconut source)
    Int32: (32, True), Int64: (64, True), UInt32: (32, False), UInt64: (64, False),  #487 (line in Coconut source)
    SInt32: (32, True), SInt64: (64, True), Fixed32: (32, False), Fixed64: (64, False),  #488 (line in Coconut source)
    SFixed32: (32, True), SFixed64: (64, True)}  #489 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #486 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def put_scalar(prim: DotProtoPrimType, x: T.Any) -> bytes:  #493 (line in Coconut source)
    """A value without the field's number."""  #494 (line in Coconut source)
    _coconut_case_match_to_2 = prim  #495 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #496 (line in Coconut source)
    if TYPE_CHECKING:  #496 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #496 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #496 (line in Coconut source)
        _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_2, String, 'String', 0)  # type: _coconut_matched_fields  #496 (line in Coconut source)
        if _coconut_match_temp_49 is not None:  #496 (line in Coconut source)
            _coconut_case_match_check_2 = True  #496 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #496 (line in Coconut source)
        return _coconut_tail_call_of(_with_length)(x.encode("utf-8"))  #497 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #498 (line in Coconut source)
        if TYPE_CHECKING:  #498 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #498 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes)):  #498 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_fields(_coconut_case_match_to_2, Bytes, 'Bytes', 0)  # type: _coconut_matched_fields  #498 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #498 (line in Coconut source)
                _coconut_case_match_check_2 = True  #498 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #498 (line in Coconut source)
            return _coconut_tail_call_of(_with_length)(bytes(x))  #499 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #500 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #500 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #500 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_2, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #500 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #500 (line in Coconut source)
                _coconut_case_match_check_2 = True  #500 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #500 (line in Coconut source)
            return b"\1" if x else b"\0"  #501 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #502 (line in Coconut source)
        if TYPE_CHECKING:  #502 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #502 (line in Coconut source)
            assert not _coconut.isinstance(prim, (_coconut.unhandled_data_type(String, 0)[0] or String, _coconut.unhandled_data_type(Bytes, 0)[0] or Bytes, _coconut.unhandled_data_type(Bool, 0)[0] or Bool))  #502 (line in Coconut source)
        _coconut_case_match_check_2 = True  #502 (line in Coconut source)
        if _coconut_case_match_check_2:  #502 (line in Coconut source)
            _coconut_case_match_check_2 = False  #502 (line in Coconut source)
            if not _coconut_case_match_check_2:  #502 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, SInt32 if TYPE_CHECKING or _coconut_type(SInt32) is _coconut_type else _coconut_checkable(SInt32)):  #502 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_2, SInt32, 'SInt32', 0)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #502 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #502 (line in Coconut source)

            if not _coconut_case_match_check_2:  #502 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, SInt64 if TYPE_CHECKING or _coconut_type(SInt64) is _coconut_type else _coconut_checkable(SInt64)):  #502 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_case_match_to_2, SInt64, 'SInt64', 0)  # type: _coconut_matched_fields  #502 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #502 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #502 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                assert _coconut.isinstance(prim, (SInt32, SInt64))  #502 (line in Coconut source)
            return _coconut_tail_call_of(varint)(zigZagEncode(in_range(*INTEGERS[type(prim)], x)))  #503 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #504 (line in Coconut source)
        if TYPE_CHECKING:  #504 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #504 (line in Coconut source)
            assert not _coconut.isinstance(prim, (_coconut.unhandled_data_type(SInt32, 0)[0] or SInt32, _coconut.unhandled_data_type(SInt64, 0)[0] or SInt64))  #504 (line in Coconut source)
        _coconut_case_match_check_2 = True  #504 (line in Coconut source)
        if _coconut_case_match_check_2:  #504 (line in Coconut source)
            _coconut_case_match_check_2 = False  #504 (line in Coconut source)
            if not _coconut_case_match_check_2:  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Int32 if TYPE_CHECKING or _coconut_type(Int32) is _coconut_type else _coconut_checkable(Int32)):  #504 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_2, Int32, 'Int32', 0)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #504 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #504 (line in Coconut source)

            if not _coconut_case_match_check_2:  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Int64 if TYPE_CHECKING or _coconut_type(Int64) is _coconut_type else _coconut_checkable(Int64)):  #504 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_2, Int64, 'Int64', 0)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #504 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #504 (line in Coconut source)

            if not _coconut_case_match_check_2:  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, UInt32 if TYPE_CHECKING or _coconut_type(UInt32) is _coconut_type else _coconut_checkable(UInt32)):  #504 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_2, UInt32, 'UInt32', 0)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #504 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #504 (line in Coconut source)

            if not _coconut_case_match_check_2:  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, UInt64 if TYPE_CHECKING or _coconut_type(UInt64) is _coconut_type else _coconut_checkable(UInt64)):  #504 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_2, UInt64, 'UInt64', 0)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #504 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #504 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                assert _coconut.isinstance(prim, (Int32, Int64, UInt32, UInt64))  #504 (line in Coconut source)
            return _coconut_tail_call_of(varint)(in_range(*INTEGERS[type(prim)], x))  #505 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #506 (line in Coconut source)
        if TYPE_CHECKING:  #506 (line in Coconut source)
            assert not _coconut.isinstance(prim, (_coconut.unhandled_data_type(Int32, 0)[0] or Int32, _coconut.unhandled_data_type(Int64, 0)[0] or Int64, _coconut.unhandled_data_type(UInt32, 0)[0] or UInt32, _coconut.unhandled_data_type(UInt64, 0)[0] or UInt64))  #506 (line in Coconut source)
        try:  #507 (line in Coconut source)
            return _pack(_LAYOUTS[type(prim)], x)  #508 (line in Coconut source)
        except _struct_error:  #509 (line in Coconut source)
            raise OverflowError(  #510 (line in Coconut source)
                f"{x!r} isn't a {type(prim).__name__.lower()}"  #511 (line in Coconut source)
                ) from None  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put_scalar)  #493 (line in Coconut source)


def _with_length(bs: bytes) -> bytes:  #515 (line in Coconut source)
    return varint(len(bs)) + bs  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #515 (line in Coconut source)


if TYPE_CHECKING:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    def _put(kind: Kind, number: int, x: T.Any) -> bytes:  #518 (line in Coconut source)
        """One value with its field's number."""  #518 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #518 (line in Coconut source)
            if _coconut.isinstance(kind, Scalar) or _coconut.isinstance(kind, EnumKind) or _coconut.isinstance(kind, MessageKind) or _coconut.isinstance(kind, WrapperKind) or _coconut.isinstance(kind, TimestampKind) or _coconut.isinstance(kind, DurationKind):  #518 (line in Coconut source)
                pass  #518 (line in Coconut source)
            else:  #518 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #518 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #521 (line in Coconut source)
            prim = kind.prim  #521 (line in Coconut source)
            return fieldHeader(number, _KIND_OF_VALUE.get(type(prim), "Varint")) + put_scalar(  #522 (line in Coconut source)
                prim, x)  #523 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #525 (line in Coconut source)
            _coconut_case_tp_5 = kind.tp  #525 (line in Coconut source)
            return fieldHeader(number, "Varint") + varint(in_range(32, True, enum_number(_coconut_case_tp_5, x)))  #526 (line in Coconut source)
        if _coconut.isinstance(kind, MessageKind):  #527 (line in Coconut source)
            _coconut_case_tp_6 = kind.tp  #527 (line in Coconut source)
            return byteString(number, _message_bytes(_coconut_case_tp_6, x))  #527 (line in Coconut source)
        if _coconut.isinstance(kind, WrapperKind):  #528 (line in Coconut source)
            inner = kind.inner  #528 (line in Coconut source)
            return byteString(  #528 (line in Coconut source)
                number, b"" if omitted(inner, x) else _put(inner, 1, x))  #529 (line in Coconut source)
        if _coconut.isinstance(kind, TimestampKind):  #531 (line in Coconut source)
            return byteString(  #532 (line in Coconut source)
                number,  #533 (line in Coconut source)
                _seconds_and_nanos(utcTimeToPOSIXSeconds(x).picoseconds // 1000, True))  #534 (line in Coconut source)
        if _coconut.isinstance(kind, DurationKind):  #536 (line in Coconut source)
            return byteString(number, _seconds_and_nanos(x.picoseconds // 1000, False))  #537 (line in Coconut source)


        raise _coconut.NotImplementedError  #518 (line in Coconut source)
else:  #518 (line in Coconut source)
    @_coconut_tco  #518 (line in Coconut source)
    @_coconut_match_params('1 kind, number, x', {"kind": 'Kind', "number": 'int', "x": 'T.Any', "return": 'bytes'})  #518 (line in Coconut source)
    def _put(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #518 (line in Coconut source)
        """One value with its field's number."""  #518 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #518 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #518 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #518 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #518 (line in Coconut source)
        if not _coconut_match_check_6:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #521 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #521 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #521 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Scalar):  #521 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Scalar and _coconut.len(_coconut_match_temp_58) == 2 else _coconut_match_data_fields(_coconut_match_temp_58, Scalar, 'Scalar', 2)  #521 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_59  #521 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #521 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #521 (line in Coconut source)
                        _coconut_match_set_name_prim = _coconut_match_temp_61[0]  #521 (line in Coconut source)
                        if not _coconut_match_kwargs:  #521 (line in Coconut source)
                            _coconut_match_check_6 = True  #521 (line in Coconut source)
            if _coconut_match_check_6:  #521 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #521 (line in Coconut source)
                number = _coconut_match_set_name_number  #521 (line in Coconut source)
                x = _coconut_match_set_name_x  #521 (line in Coconut source)

                return fieldHeader(number, _KIND_OF_VALUE.get(type(prim), "Varint")) + put_scalar(  #522 (line in Coconut source)
                    prim, x)  #523 (line in Coconut source)

        if not _coconut_match_check_6:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #525 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #525 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #525 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #525 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, EnumKind):  #525 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is EnumKind and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, EnumKind, 'EnumKind', 2)  #525 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_63  #525 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_64  #525 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #525 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_65[0]  #525 (line in Coconut source)
                        if not _coconut_match_kwargs:  #525 (line in Coconut source)
                            _coconut_match_check_6 = True  #525 (line in Coconut source)
            if _coconut_match_check_6:  #525 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #525 (line in Coconut source)
                number = _coconut_match_set_name_number  #525 (line in Coconut source)
                x = _coconut_match_set_name_x  #525 (line in Coconut source)

                return fieldHeader(number, "Varint") + varint(in_range(32, True, enum_number(tp, x)))  #526 (line in Coconut source)

        if not _coconut_match_check_6:  #527 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #527 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #527 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #527 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #527 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #527 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, MessageKind):  #527 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is MessageKind and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, MessageKind, 'MessageKind', 1)  #527 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_67  #527 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_68  #527 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #527 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_69[0]  #527 (line in Coconut source)
                        if not _coconut_match_kwargs:  #527 (line in Coconut source)
                            _coconut_match_check_6 = True  #527 (line in Coconut source)
            if _coconut_match_check_6:  #527 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #527 (line in Coconut source)
                number = _coconut_match_set_name_number  #527 (line in Coconut source)
                x = _coconut_match_set_name_x  #527 (line in Coconut source)

                return _coconut_tail_call_of(byteString)(number, _message_bytes(tp, x))  #527 (line in Coconut source)

        if not _coconut_match_check_6:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #528 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #528 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #528 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #528 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, WrapperKind):  #528 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is WrapperKind and _coconut.len(_coconut_match_temp_70) == 1 else _coconut_match_data_fields(_coconut_match_temp_70, WrapperKind, 'WrapperKind', 1)  #528 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_71  #528 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_72  #528 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #528 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_73[0]  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_6 = True  #528 (line in Coconut source)
            if _coconut_match_check_6:  #528 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #528 (line in Coconut source)
                number = _coconut_match_set_name_number  #528 (line in Coconut source)
                x = _coconut_match_set_name_x  #528 (line in Coconut source)

                return _coconut_tail_call_of(byteString)(  #528 (line in Coconut source)
                    number, b"" if omitted(inner, x) else _put(inner, 1, x))  #529 (line in Coconut source)

        if not _coconut_match_check_6:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #531 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #531 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, TimestampKind):  #531 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is TimestampKind and _coconut.len(_coconut_match_temp_74) == 0 else _coconut_match_data_fields(_coconut_match_temp_74, TimestampKind, 'TimestampKind', 0)  #531 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_75  #531 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #531 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_6 = True  #531 (line in Coconut source)
            if _coconut_match_check_6:  #531 (line in Coconut source)
                number = _coconut_match_set_name_number  #531 (line in Coconut source)
                x = _coconut_match_set_name_x  #531 (line in Coconut source)

                return _coconut_tail_call_of(byteString)(  #532 (line in Coconut source)
                    number,  #533 (line in Coconut source)
                    _seconds_and_nanos(utcTimeToPOSIXSeconds(x).picoseconds // 1000, True))  #534 (line in Coconut source)

        if not _coconut_match_check_6:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #536 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("number" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #536 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("number")  #536 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, DurationKind):  #536 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is DurationKind and _coconut.len(_coconut_match_temp_78) == 0 else _coconut_match_data_fields(_coconut_match_temp_78, DurationKind, 'DurationKind', 0)  #536 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_79  #536 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #536 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_6 = True  #536 (line in Coconut source)
            if _coconut_match_check_6:  #536 (line in Coconut source)
                number = _coconut_match_set_name_number  #536 (line in Coconut source)
                x = _coconut_match_set_name_x  #536 (line in Coconut source)

                return _coconut_tail_call_of(byteString)(number, _seconds_and_nanos(x.picoseconds // 1000, False))  #537 (line in Coconut source)



        if _coconut_match_check_6 is False:  #518 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put', _coconut_match_args, _coconut_match_kwargs)  #518 (line in Coconut source)




_SECOND = 10**9  #540 (line in Coconut source)


def _seconds_and_nanos(nanos: int, floors: bool) -> bytes:  #543 (line in Coconut source)
    """A time's seconds, and the rest, which has the same sign unless it's a moment."""  #544 (line in Coconut source)
    _coconut_where_seconds_0 = nanos // _SECOND if floors or nanos >= 0 else -(-nanos // _SECOND)  #552 (line in Coconut source)


    return b"".join([  #545 (line in Coconut source)
        b"" if n == 0 else _put(Scalar(prim, int), i, n)  #546 (line in Coconut source)
        for i, prim, n in (  #547 (line in Coconut source)
            (1, Int64(), _coconut_where_seconds_0),  #548 (line in Coconut source)
            (2, Int32(), nanos - _coconut_where_seconds_0 * _SECOND))])  #549 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds_and_nanos)  #543 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def _put_field(spec: Spec, x: T.Any) -> bytes:  #555 (line in Coconut source)
    """A field's value, whichever shape it has."""  #556 (line in Coconut source)
    _coconut_case_match_to_3 = spec.shape  #557 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #558 (line in Coconut source)
    if TYPE_CHECKING:  #558 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #558 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut.unmatched  #558 (line in Coconut source)
        kind = _coconut.unmatched  #558 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, One):  #558 (line in Coconut source)
        _coconut_match_temp_82 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is One and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, One, 'One', 1)  #558 (line in Coconut source)
        if _coconut_match_temp_82 is not None:  #558 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut_match_temp_82[0]  #558 (line in Coconut source)
            _coconut_case_match_check_3 = True  #558 (line in Coconut source)
    if _coconut_case_match_check_3:  #558 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #558 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #558 (line in Coconut source)
        if omitted(kind, x):  #559 (line in Coconut source)
            return b""  #559 (line in Coconut source)
        return _coconut_tail_call_of(_put)(kind, spec.number, x)  #559 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #560 (line in Coconut source)
        if TYPE_CHECKING:  #560 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #560 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #560 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut.unmatched  #560 (line in Coconut source)
            kind = _coconut.unmatched  #560 (line in Coconut source)
            wraps = _coconut.unmatched  #560 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Perhaps):  #560 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Perhaps and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, Perhaps, 'Perhaps', 2)  #560 (line in Coconut source)
            if _coconut_match_temp_83 is not None:  #560 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_83[0]  #560 (line in Coconut source)
                _coconut_match_set_name_wraps = _coconut_match_temp_83[1]  #560 (line in Coconut source)
                _coconut_case_match_check_3 = True  #560 (line in Coconut source)
        if _coconut_case_match_check_3:  #560 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #560 (line in Coconut source)
            wraps = _coconut_match_set_name_wraps  #560 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #560 (line in Coconut source)
            if x is None or (isinstance)(x, Nothing):  #561 (line in Coconut source)
                return b""  #561 (line in Coconut source)
            return _coconut_tail_call_of(_put)(  #561 (line in Coconut source)
                kind, spec.number, x.x if wraps else x)  #562 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #564 (line in Coconut source)
        if TYPE_CHECKING:  #564 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #564 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #564 (line in Coconut source)
            _coconut_match_set_name_packed = _coconut.unmatched  #564 (line in Coconut source)
            kind = _coconut.unmatched  #564 (line in Coconut source)
            packed = _coconut.unmatched  #564 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Many):  #564 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Many and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, Many, 'Many', 3)  #564 (line in Coconut source)
            if _coconut_match_temp_84 is not None:  #564 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_84[0]  #564 (line in Coconut source)
                _coconut_match_set_name_packed = _coconut_match_temp_84[1]  #564 (line in Coconut source)
                _coconut_case_match_check_3 = True  #564 (line in Coconut source)
        if _coconut_case_match_check_3:  #564 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #564 (line in Coconut source)
            packed = _coconut_match_set_name_packed  #564 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #564 (line in Coconut source)
            values = list(toList(x))  #565 (line in Coconut source)
            if not values:  #567 (line in Coconut source)
                return b""  #567 (line in Coconut source)
            if packed:  #571 (line in Coconut source)
                return _coconut_tail_call_of(byteString)(  #568 (line in Coconut source)
                        spec.number, b"".join([_put_packed(kind, y) for y in values]))  #569 (line in Coconut source)
            return b"".join([_put(kind, spec.number, y) for y in values])  #572 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #574 (line in Coconut source)
        if TYPE_CHECKING:  #574 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #574 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #574 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #574 (line in Coconut source)
            key = _coconut.unmatched  #574 (line in Coconut source)
            value = _coconut.unmatched  #574 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Table):  #574 (line in Coconut source)
            _coconut_match_temp_85 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Table and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, Table, 'Table', 2)  #574 (line in Coconut source)
            if _coconut_match_temp_85 is not None:  #574 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_85[0]  #574 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_85[1]  #574 (line in Coconut source)
                _coconut_case_match_check_3 = True  #574 (line in Coconut source)
        if _coconut_case_match_check_3:  #574 (line in Coconut source)
            key = _coconut_match_set_name_key  #574 (line in Coconut source)
            value = _coconut_match_set_name_value  #574 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #574 (line in Coconut source)
            return b"".join([  #575 (line in Coconut source)
                byteString(spec.number, _put(key, 1, k) + _put(value, 2, v))  #576 (line in Coconut source)
                for k, v in x.items()])  #577 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #579 (line in Coconut source)
        if TYPE_CHECKING:  #579 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #579 (line in Coconut source)
            _coconut_match_set_name_options = _coconut.unmatched  #579 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut.unmatched  #579 (line in Coconut source)
            options = _coconut.unmatched  #579 (line in Coconut source)
            wraps = _coconut.unmatched  #579 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Alternatives):  #579 (line in Coconut source)
            _coconut_match_temp_86 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is Alternatives and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, Alternatives, 'Alternatives', 2)  #579 (line in Coconut source)
            if _coconut_match_temp_86 is not None:  #579 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_86[0]  #579 (line in Coconut source)
                _coconut_match_set_name_wraps = _coconut_match_temp_86[1]  #579 (line in Coconut source)
                _coconut_case_match_check_3 = True  #579 (line in Coconut source)
        if _coconut_case_match_check_3:  #579 (line in Coconut source)
            options = _coconut_match_set_name_options  #579 (line in Coconut source)
            wraps = _coconut_match_set_name_wraps  #579 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #579 (line in Coconut source)
            if x is None or (isinstance)(x, Nothing):  #580 (line in Coconut source)
                return b""  #580 (line in Coconut source)
            return _coconut_tail_call_of(_put_option)(  #580 (line in Coconut source)
                options, x.x if wraps else x)  #581 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #557 (line in Coconut source)
        if TYPE_CHECKING:  #557 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #557 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, One) or _coconut.isinstance(_coconut_case_match_to_3, Perhaps) or _coconut.isinstance(_coconut_case_match_to_3, Many) or _coconut.isinstance(_coconut_case_match_to_3, Table) or _coconut.isinstance(_coconut_case_match_to_3, Alternatives):  #557 (line in Coconut source)
                _coconut.match_already_handled()  #557 (line in Coconut source)
            else:  #557 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #557 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #557 (line in Coconut source)
            assert not _coconut.isinstance(spec.shape, (One, Perhaps, Many, Table, Alternatives))  #557 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_field)  #555 (line in Coconut source)


if TYPE_CHECKING:  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    def _put_packed(kind: Kind, x: T.Any) -> bytes:  #585 (line in Coconut source)

        if _coconut.isinstance(kind, EnumKind):  #587 (line in Coconut source)
            tp = kind.tp  #587 (line in Coconut source)
            return varint(in_range(32, True, enum_number(tp, x)))  #587 (line in Coconut source)
        return put_scalar(T.cast(T.Any, kind).prim, x)  #588 (line in Coconut source)


else:  #585 (line in Coconut source)
    @_coconut_tco  #585 (line in Coconut source)
    @_coconut_match_params('0 kind, x', {"kind": 'Kind', "x": 'T.Any', "return": 'bytes'})  #585 (line in Coconut source)
    def _put_packed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #585 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #585 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #585 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #585 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #585 (line in Coconut source)
        if not _coconut_match_check_7:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #587 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0]  #587 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_87, EnumKind):  #587 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is EnumKind and _coconut.len(_coconut_match_temp_87) == 2 else _coconut_match_data_fields(_coconut_match_temp_87, EnumKind, 'EnumKind', 2)  #587 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_88  #587 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #587 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_89[0]  #587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #587 (line in Coconut source)
                            _coconut_match_check_7 = True  #587 (line in Coconut source)
            if _coconut_match_check_7:  #587 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #587 (line in Coconut source)
                x = _coconut_match_set_name_x  #587 (line in Coconut source)

                return _coconut_tail_call_of(varint)(in_range(32, True, enum_number(tp, x)))  #587 (line in Coconut source)

        if not _coconut_match_check_7:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #588 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #588 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #588 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_90  #588 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_91  #588 (line in Coconut source)
                if not _coconut_match_kwargs:  #588 (line in Coconut source)
                    _coconut_match_check_7 = True  #588 (line in Coconut source)
            if _coconut_match_check_7:  #588 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #588 (line in Coconut source)
                x = _coconut_match_set_name_x  #588 (line in Coconut source)

                return _coconut_tail_call_of(put_scalar)(T.cast(T.Any, kind).prim, x)  #588 (line in Coconut source)



        if _coconut_match_check_7 is False:  #585 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_packed', _coconut_match_args, _coconut_match_kwargs)  #585 (line in Coconut source)




def option_of(options: T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...], x: T.Any) -> Spec:  #591 (line in Coconut source)
    """The field that a oneof's constructor is."""  #592 (line in Coconut source)
    return [spec for con, spec in options if type(x) is con][0]  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option_of)  #591 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def _put_option(options: T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...], x: T.Any) -> bytes:  #596 (line in Coconut source)
    """(It's written even if it's a default, since that says which one it is.)"""  #597 (line in Coconut source)
    _coconut_where_spec_0 = option_of(options, x)  #599 (line in Coconut source)
    _coconut_where_kind_0 = T.cast(T.Any, _coconut_where_spec_0.shape).kind  #600 (line in Coconut source)


    return _coconut_tail_call_of(_put)(_coconut_where_kind_0, _coconut_where_spec_0.number, x[0])  #598 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_option)  #596 (line in Coconut source)


if TYPE_CHECKING:  #603 (line in Coconut source)
    @_coconut_tco  #603 (line in Coconut source)
    def _message_bytes(tp: T.Any, x: T.Any) -> bytes:  #603 (line in Coconut source)

        _coconut_case_x_5 = x  #605 (line in Coconut source)
        if (defines)(_coconut_case_x_5, "__encodeMessage__"):  #605 (line in Coconut source)
            return method(_coconut_case_x_5, "__encodeMessage__")()  #605 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #606 (line in Coconut source)
        return b"".join([  #606 (line in Coconut source)
            _put_field(spec, getattr(_coconut_case_x_6, spec.attribute)) for spec in specs_of(tp)])  #607 (line in Coconut source)


else:  #603 (line in Coconut source)
    @_coconut_tco  #603 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'bytes'})  #603 (line in Coconut source)
    def _message_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #603 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #603 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #603 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #603 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #603 (line in Coconut source)
        if not _coconut_match_check_8:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #605 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #605 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #605 (line in Coconut source)
                if not _coconut_match_kwargs:  #605 (line in Coconut source)
                    _coconut_match_check_8 = True  #605 (line in Coconut source)
            if _coconut_match_check_8:  #605 (line in Coconut source)
                x = _coconut_match_set_name_x  #605 (line in Coconut source)
                if (defines)(x, "__encodeMessage__"):  #605 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__encodeMessage__"))()  #605 (line in Coconut source)
                else:  #605 (line in Coconut source)
                    _coconut_match_check_8 = False  #605 (line in Coconut source)

        if not _coconut_match_check_8:  #606 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #606 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #606 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #606 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #606 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_93  #606 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_94  #606 (line in Coconut source)
                if not _coconut_match_kwargs:  #606 (line in Coconut source)
                    _coconut_match_check_8 = True  #606 (line in Coconut source)
            if _coconut_match_check_8:  #606 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #606 (line in Coconut source)
                x = _coconut_match_set_name_x  #606 (line in Coconut source)

                return b"".join([  #606 (line in Coconut source)
                    _put_field(spec, getattr(x, spec.attribute)) for spec in specs_of(tp)])  #607 (line in Coconut source)



        if _coconut_match_check_8 is False:  #603 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message_bytes', _coconut_match_args, _coconut_match_kwargs)  #603 (line in Coconut source)




@_coconut_tco  #611 (line in Coconut source)
def toLazyByteString(x: T.Any, tp: T.Any=None) -> bytes:  #611 (line in Coconut source)
    """
    toLazyByteString :: Message a => a -> ByteString
    -- a generic type's arguments have to be given, in the type
    """  #615 (line in Coconut source)
    return _coconut_tail_call_of(_message_bytes)((type(x) if tp is None else tp), x)  #616 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyByteString)  #611 (line in Coconut source)


_FIXED: T.Dict[type, _coconut.typing.Callable[[ParsedField], T.Any]] = {  #622 (line in Coconut source)
    Fixed32: _Decode.fixed32.reads, SFixed32: _Decode.sfixed32.reads,  #623 (line in Coconut source)
    Fixed64: _Decode.fixed64.reads, SFixed64: _Decode.sfixed64.reads,  #624 (line in Coconut source)
    Float: _Decode.float.reads, Double: _Decode.double.reads,  #625 (line in Coconut source)
    Int32: _Decode.int32.reads, Int64: _Decode.int64.reads,  #626 (line in Coconut source)
    UInt32: _Decode.uint32.reads, UInt64: _Decode.uint64.reads,  #627 (line in Coconut source)
    SInt32: _Decode.sint32.reads, SInt64: _Decode.sint64.reads,  #628 (line in Coconut source)
    Bool: _Decode.bool.reads,  #629 (line in Coconut source)
    String: _Decode.text.reads,  #630 (line in Coconut source)
    Bytes: _Decode.byteString.reads}  #631 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #622 (line in Coconut source)


if TYPE_CHECKING:  #635 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    def _get(kind: Kind, field: ParsedField) -> T.Any:  #635 (line in Coconut source)
        """One value."""  #635 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #635 (line in Coconut source)
            if _coconut.isinstance(kind, Scalar) or _coconut.isinstance(kind, EnumKind) or _coconut.isinstance(kind, MessageKind) or _coconut.isinstance(kind, WrapperKind) or _coconut.isinstance(kind, TimestampKind) or _coconut.isinstance(kind, DurationKind):  #635 (line in Coconut source)
                pass  #635 (line in Coconut source)
            else:  #635 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #635 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #638 (line in Coconut source)
            prim = kind.prim  #638 (line in Coconut source)
            cls = kind.cls  #638 (line in Coconut source)
            _coconut_where_value_0 = _FIXED[type(prim)](field)  #640 (line in Coconut source)
            return cls(_coconut_where_value_0) if (is_a)(cls, FixedInt) else _coconut_where_value_0  #639 (line in Coconut source)

        if _coconut.isinstance(kind, EnumKind):  #641 (line in Coconut source)
            _coconut_case_tp_7 = kind.tp  #641 (line in Coconut source)
            is_open = kind.is_open  #641 (line in Coconut source)
            return _enum_value(  #641 (line in Coconut source)
                _coconut_case_tp_7, is_open, _Decode.int32.reads(field))  #642 (line in Coconut source)
        if _coconut.isinstance(kind, MessageKind):  #644 (line in Coconut source)
            _coconut_case_tp_8 = kind.tp  #644 (line in Coconut source)
            return _embedded(  #644 (line in Coconut source)
                _coconut_partial(_message_from, _coconut_case_tp_8), _Decode.from_bytes(field))  #645 (line in Coconut source)
        if _coconut.isinstance(kind, WrapperKind):  #647 (line in Coconut source)
            inner = kind.inner  #647 (line in Coconut source)
            return _embedded(  #647 (line in Coconut source)
                lambda fields: _get(inner, fields[-1][1]) if fields else default_value(inner),  #648 (line in Coconut source)
                _Decode.from_bytes(field))  #649 (line in Coconut source)
        if _coconut.isinstance(kind, TimestampKind):  #651 (line in Coconut source)
            return posixSecondsToUTCTime(_time_from(field))  #651 (line in Coconut source)
        if _coconut.isinstance(kind, DurationKind):  #652 (line in Coconut source)
            return _time_from(field)  #652 (line in Coconut source)


        raise _coconut.NotImplementedError  #635 (line in Coconut source)
else:  #635 (line in Coconut source)
    @_coconut_tco  #635 (line in Coconut source)
    @_coconut_match_params('1 kind, field', {"kind": 'Kind', "field": 'ParsedField', "return": 'T.Any'})  #635 (line in Coconut source)
    def _get(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #635 (line in Coconut source)
        """One value."""  #635 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #635 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #635 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #635 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #635 (line in Coconut source)
        if not _coconut_match_check_9:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0]  #638 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #638 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Scalar):  #638 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Scalar and _coconut.len(_coconut_match_temp_95) == 2 else _coconut_match_data_fields(_coconut_match_temp_95, Scalar, 'Scalar', 2)  #638 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_96  #638 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #638 (line in Coconut source)
                        _coconut_match_set_name_prim = _coconut_match_temp_97[0]  #638 (line in Coconut source)
                        _coconut_match_set_name_cls = _coconut_match_temp_97[1]  #638 (line in Coconut source)
                        if not _coconut_match_kwargs:  #638 (line in Coconut source)
                            _coconut_match_check_9 = True  #638 (line in Coconut source)
            if _coconut_match_check_9:  #638 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #638 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #638 (line in Coconut source)
                field = _coconut_match_set_name_field  #638 (line in Coconut source)

                _coconut_where_value_0 = _FIXED[type(prim)](field)  #640 (line in Coconut source)
                if (is_a)(cls, FixedInt):  #639 (line in Coconut source)
                    return _coconut_tail_call_of(cls)(_coconut_where_value_0)  #639 (line in Coconut source)
                return _coconut_where_value_0  #639 (line in Coconut source)


        if not _coconut_match_check_9:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0]  #641 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #641 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, EnumKind):  #641 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is EnumKind and _coconut.len(_coconut_match_temp_98) == 2 else _coconut_match_data_fields(_coconut_match_temp_98, EnumKind, 'EnumKind', 2)  #641 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_99  #641 (line in Coconut source)
                    if _coconut_match_temp_100 is not None:  #641 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_100[0]  #641 (line in Coconut source)
                        _coconut_match_set_name_is_open = _coconut_match_temp_100[1]  #641 (line in Coconut source)
                        if not _coconut_match_kwargs:  #641 (line in Coconut source)
                            _coconut_match_check_9 = True  #641 (line in Coconut source)
            if _coconut_match_check_9:  #641 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #641 (line in Coconut source)
                is_open = _coconut_match_set_name_is_open  #641 (line in Coconut source)
                field = _coconut_match_set_name_field  #641 (line in Coconut source)

                return _coconut_tail_call_of(_enum_value)(  #641 (line in Coconut source)
                    tp, is_open, _Decode.int32.reads(field))  #642 (line in Coconut source)

        if not _coconut_match_check_9:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0]  #644 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #644 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_101, MessageKind):  #644 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is MessageKind and _coconut.len(_coconut_match_temp_101) == 1 else _coconut_match_data_fields(_coconut_match_temp_101, MessageKind, 'MessageKind', 1)  #644 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_102  #644 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #644 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_103[0]  #644 (line in Coconut source)
                        if not _coconut_match_kwargs:  #644 (line in Coconut source)
                            _coconut_match_check_9 = True  #644 (line in Coconut source)
            if _coconut_match_check_9:  #644 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #644 (line in Coconut source)
                field = _coconut_match_set_name_field  #644 (line in Coconut source)

                return _coconut_tail_call_of(_embedded)(_coconut_partial(  #644 (line in Coconut source)
                    _message_from, tp), _Decode.from_bytes(field))  #645 (line in Coconut source)

        if not _coconut_match_check_9:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #647 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0]  #647 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #647 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, WrapperKind):  #647 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is WrapperKind and _coconut.len(_coconut_match_temp_104) == 1 else _coconut_match_data_fields(_coconut_match_temp_104, WrapperKind, 'WrapperKind', 1)  #647 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_105  #647 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #647 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_106[0]  #647 (line in Coconut source)
                        if not _coconut_match_kwargs:  #647 (line in Coconut source)
                            _coconut_match_check_9 = True  #647 (line in Coconut source)
            if _coconut_match_check_9:  #647 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #647 (line in Coconut source)
                field = _coconut_match_set_name_field  #647 (line in Coconut source)

                return _coconut_tail_call_of(_embedded)(  #647 (line in Coconut source)
                    lambda fields: _get(inner, fields[-1][1]) if fields else default_value(inner),  #648 (line in Coconut source)
                    _Decode.from_bytes(field))  #649 (line in Coconut source)

        if not _coconut_match_check_9:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #651 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #651 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #651 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #651 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_107, TimestampKind):  #651 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_107 if _coconut_type(_coconut_match_temp_107) is TimestampKind and _coconut.len(_coconut_match_temp_107) == 0 else _coconut_match_data_fields(_coconut_match_temp_107, TimestampKind, 'TimestampKind', 0)  #651 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_108  #651 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #651 (line in Coconut source)
                        if not _coconut_match_kwargs:  #651 (line in Coconut source)
                            _coconut_match_check_9 = True  #651 (line in Coconut source)
            if _coconut_match_check_9:  #651 (line in Coconut source)
                field = _coconut_match_set_name_field  #651 (line in Coconut source)

                return _coconut_tail_call_of(posixSecondsToUTCTime)(_time_from(field))  #651 (line in Coconut source)

        if not _coconut_match_check_9:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #652 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)):  #652 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0]  #652 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #652 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, DurationKind):  #652 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_temp_110 if _coconut_type(_coconut_match_temp_110) is DurationKind and _coconut.len(_coconut_match_temp_110) == 0 else _coconut_match_data_fields(_coconut_match_temp_110, DurationKind, 'DurationKind', 0)  #652 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_111  #652 (line in Coconut source)
                    if _coconut_match_temp_112 is not None:  #652 (line in Coconut source)
                        if not _coconut_match_kwargs:  #652 (line in Coconut source)
                            _coconut_match_check_9 = True  #652 (line in Coconut source)
            if _coconut_match_check_9:  #652 (line in Coconut source)
                field = _coconut_match_set_name_field  #652 (line in Coconut source)

                return _coconut_tail_call_of(_time_from)(field)  #652 (line in Coconut source)



        if _coconut_match_check_9 is False:  #635 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _get', _coconut_match_args, _coconut_match_kwargs)  #635 (line in Coconut source)




def _enum_value(tp: T.Any, is_open: bool, n: int) -> T.Any:  #655 (line in Coconut source)
    _coconut_case_match_to_4 = enum_from(tp, n)  #656 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #657 (line in Coconut source)
    if TYPE_CHECKING:  #657 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #657 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #657 (line in Coconut source)
        x = _coconut.unmatched  #657 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #657 (line in Coconut source)
        _coconut_match_temp_113 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #657 (line in Coconut source)
        if _coconut_match_temp_113 is not None:  #657 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_113[0]  #657 (line in Coconut source)
            _coconut_case_match_check_4 = True  #657 (line in Coconut source)
    if _coconut_case_match_check_4:  #657 (line in Coconut source)
        x = _coconut_match_set_name_x  #657 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #657 (line in Coconut source)
        return x  #658 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #659 (line in Coconut source)
        if TYPE_CHECKING:  #659 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #659 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #659 (line in Coconut source)
            _coconut_match_temp_114 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #659 (line in Coconut source)
            if _coconut_match_temp_114 is not None:  #659 (line in Coconut source)
                _coconut_case_match_check_4 = True  #659 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #659 (line in Coconut source)
            if is_open:  #660 (line in Coconut source)
                return n  #661 (line in Coconut source)
            raise BinaryError(f"{nameOf(tp)} has nothing with the number {n}")  #662 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #656 (line in Coconut source)
        if TYPE_CHECKING:  #656 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #656 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #656 (line in Coconut source)
                _coconut.match_already_handled()  #656 (line in Coconut source)
            else:  #656 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #656 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #656 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enum_value)  #655 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #665 (line in Coconut source)

def _embedded(reads: _coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[int, ParsedField])]], _coconut_typevar_A_1], bs: bytes) -> _coconut_typevar_A_1:  #665 (line in Coconut source)
    try:  #666 (line in Coconut source)
        return reads(list(wire_fields(bs)))  #667 (line in Coconut source)
    except ParseError as problem:  #668 (line in Coconut source)
        raise EmbeddedError("Failed to parse embedded message", problem) from problem  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_embedded)  #665 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _time_from(field: ParsedField) -> NominalDiffTime:  #672 (line in Coconut source)
    _coconut_where_parts_0: T.Dict[int, T.Any] = dict(_embedded(ident, _Decode.from_bytes(field)))  #674 (line in Coconut source)
    _coconut_where_seconds_1 = _Decode.int64.reads(_coconut_where_parts_0[1]) if 1 in _coconut_where_parts_0 else 0  #675 (line in Coconut source)
    _coconut_where_nanos_0 = _Decode.int32.reads(_coconut_where_parts_0[2]) if 2 in _coconut_where_parts_0 else 0  #676 (line in Coconut source)


    return _coconut_tail_call_of(NominalDiffTime)((_coconut_where_seconds_1 * _SECOND + _coconut_where_nanos_0) * 1000)  #673 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time_from)  #672 (line in Coconut source)


def _many(kind: Kind, field: ParsedField) -> T.List[T.Any]:  #679 (line in Coconut source)
    """
    A repeated field's values: one, or as many as there are if it's packed, whatever its
    schema says.
    """  #683 (line in Coconut source)
    _coconut_case_match_to_5 = (kind, field)  #684 (line in Coconut source)
    if not TYPE_CHECKING:  #685 (line in Coconut source)
        _coconut_match_temp_115 = _coconut_sentinel  #685 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #685 (line in Coconut source)
    if TYPE_CHECKING:  #685 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #685 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #685 (line in Coconut source)
        _coconut_match_set_name_prim = _coconut.unmatched  #685 (line in Coconut source)
        _coconut_match_set_name_bs = _coconut.unmatched  #685 (line in Coconut source)
        prim = _coconut.unmatched  #685 (line in Coconut source)
        bs = _coconut.unmatched  #685 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #685 (line in Coconut source)
        _coconut_match_temp_116 = _coconut_case_match_to_5[0]  #685 (line in Coconut source)
        _coconut_match_temp_117 = _coconut_case_match_to_5[1]  #685 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_116, Scalar)) and (_coconut.isinstance(_coconut_match_temp_117, LengthDelimitedField if TYPE_CHECKING or _coconut_type(LengthDelimitedField) is _coconut_type else _coconut_checkable(LengthDelimitedField))):  #685 (line in Coconut source)
            _coconut_match_temp_118 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is Scalar and _coconut.len(_coconut_match_temp_116) == 2 else _coconut_match_data_fields(_coconut_match_temp_116, Scalar, 'Scalar', 2)  #685 (line in Coconut source)
            _coconut_match_temp_115 = _coconut_match_fields(_coconut_match_temp_117, LengthDelimitedField, 'LengthDelimitedField', 1)  # type: _coconut_matched_fields  #685 (line in Coconut source)
            if (_coconut_match_temp_118 is not None) and (_coconut_match_temp_115 is not None):  #685 (line in Coconut source)
                _coconut_match_set_name_prim = _coconut_match_temp_118[0]  #685 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_115[0]  #685 (line in Coconut source)
                _coconut_case_match_check_5 = True  #685 (line in Coconut source)
    if _coconut_case_match_check_5:  #685 (line in Coconut source)
        prim = _coconut_match_set_name_prim  #685 (line in Coconut source)
        bs = _coconut_match_set_name_bs  #685 (line in Coconut source)
    if _coconut_case_match_check_5 and not (_coconut.bool() if TYPE_CHECKING else (_can_pack(kind))):  #685 (line in Coconut source)
        _coconut_case_match_check_5 = False  #685 (line in Coconut source)

    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #685 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Scalar(prim, _), LengthDelimitedField(bs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #685 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #685 (line in Coconut source)
        if TYPE_CHECKING:  #685 (line in Coconut source)
            assert _coconut.isinstance(kind, Scalar)  #685 (line in Coconut source)
            assert _can_pack(kind)  #685 (line in Coconut source)
        return [_get(kind, x)  #686 (line in Coconut source)
            for x in _unpacked(_KIND_OF_VALUE.get(type(prim), "Varint"), bs)]  #687 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #689 (line in Coconut source)
        if TYPE_CHECKING:  #689 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #689 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #689 (line in Coconut source)
            _coconut_match_set_name_bs = _coconut.unmatched  #689 (line in Coconut source)
            bs = _coconut.unmatched  #689 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #689 (line in Coconut source)
            _coconut_match_temp_119 = _coconut_case_match_to_5[0]  #689 (line in Coconut source)
            _coconut_match_temp_120 = _coconut_case_match_to_5[1]  #689 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_119, EnumKind)) and ((not TYPE_CHECKING and _coconut_match_temp_115 is _coconut_match_temp_120 or _coconut.isinstance(_coconut_match_temp_120, LengthDelimitedField if TYPE_CHECKING or _coconut_type(LengthDelimitedField) is _coconut_type else _coconut_checkable(LengthDelimitedField)))):  #689 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_temp_119 if _coconut_type(_coconut_match_temp_119) is EnumKind and _coconut.len(_coconut_match_temp_119) == 2 else _coconut_match_data_fields(_coconut_match_temp_119, EnumKind, 'EnumKind', 2)  #689 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_fields(_coconut_match_temp_120, LengthDelimitedField, 'LengthDelimitedField', 1) if TYPE_CHECKING or _coconut_match_temp_115 is not _coconut_match_temp_120 else _coconut_match_temp_120  # type: _coconut_matched_fields  #689 (line in Coconut source)
                if (_coconut_match_temp_121 is not None) and (_coconut_match_temp_122 is not None):  #689 (line in Coconut source)
                    _coconut_match_set_name_bs = _coconut_match_temp_122[0]  #689 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #689 (line in Coconut source)
        if _coconut_case_match_check_5:  #689 (line in Coconut source)
            bs = _coconut_match_set_name_bs  #689 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #689 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (EnumKind(_, _), LengthDelimitedField(bs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #689 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #689 (line in Coconut source)
            if TYPE_CHECKING:  #689 (line in Coconut source)
                assert _coconut.isinstance(kind, EnumKind)  #690 (line in Coconut source)
            return [_get(kind, x) for x in _unpacked("Varint", bs)]  #690 (line in Coconut source)
    if TYPE_CHECKING:  #692 (line in Coconut source)
        bs = _coconut_sentinel  #692 (line in Coconut source)
    return [_get(kind, field),]  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_many)  #679 (line in Coconut source)


def _unpacked(wire_type: WireType, bs: bytes) -> T.List[ParsedField]:  #695 (line in Coconut source)
    """Each of a packed field's values, as if it had a field of its own."""  #696 (line in Coconut source)
    _coconut_case_match_to_6 = wire_type  #697 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #698 (line in Coconut source)
    if TYPE_CHECKING:  #698 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #698 (line in Coconut source)
    if _coconut_case_match_to_6 == "Varint":  #698 (line in Coconut source)
        _coconut_case_match_check_6 = True  #698 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #698 (line in Coconut source)
        return [_Decode.VarintField(n) for n in _Decode.unpacked_varints(bs)]  #699 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #700 (line in Coconut source)
        if TYPE_CHECKING:  #700 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #700 (line in Coconut source)
        if _coconut_case_match_to_6 == "Fixed32":  #700 (line in Coconut source)
            _coconut_case_match_check_6 = True  #700 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #700 (line in Coconut source)
            return [_Decode.Fixed32Field(x) for x in _pieces(4, bs)]  #701 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #702 (line in Coconut source)
        return [_Decode.Fixed64Field(x) for x in _pieces(8, bs)]  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpacked)  #695 (line in Coconut source)


def _pieces(size: int, bs: bytes) -> T.List[bytes]:  #706 (line in Coconut source)
    if len(bs) % size:  #707 (line in Coconut source)
        raise BinaryError("a packed field with a part of a number")  #708 (line in Coconut source)
    return [bs[i:i + size] for i in range(0, len(bs), size)]  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #706 (line in Coconut source)


if TYPE_CHECKING:  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def _together(kind: Kind, fields: T.List[ParsedField]) -> ParsedField:  #712 (line in Coconut source)
        """All of a field's values as one: the last, or a message that's made from all of them."""  #712 (line in Coconut source)

        if _coconut.isinstance(kind, Scalar):  #715 (line in Coconut source)
            return fields[-1]  #715 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #716 (line in Coconut source)
            return fields[-1]  #716 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #717 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and _coconut.len(fields) == 1:  #717 (line in Coconut source)
            field = fields[0]  # pyright: ignore[reportGeneralTypeIssues]  #717 (line in Coconut source)
            return field  #717 (line in Coconut source)
        return LengthDelimitedField(b"".join(map(_Decode.from_bytes, fields)))  #718 (line in Coconut source)


else:  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    @_coconut_match_params('1 kind, fields', {"kind": 'Kind', "fields": 'T.List[ParsedField]', "return": 'ParsedField'})  #712 (line in Coconut source)
    def _together(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #712 (line in Coconut source)
        """All of a field's values as one: the last, or a message that's made from all of them."""  #712 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #712 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #712 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #712 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #712 (line in Coconut source)
        if not _coconut_match_check_10:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0]  #715 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #715 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_123, Scalar):  #715 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_123 if _coconut_type(_coconut_match_temp_123) is Scalar and _coconut.len(_coconut_match_temp_123) == 2 else _coconut_match_data_fields(_coconut_match_temp_123, Scalar, 'Scalar', 2)  #715 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_124  #715 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #715 (line in Coconut source)
                        if not _coconut_match_kwargs:  #715 (line in Coconut source)
                            _coconut_match_check_10 = True  #715 (line in Coconut source)
            if _coconut_match_check_10:  #715 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #715 (line in Coconut source)

                return fields[-1]  #715 (line in Coconut source)

        if not _coconut_match_check_10:  #716 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #716 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)):  #716 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #716 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #716 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, EnumKind):  #716 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_temp_126 if _coconut_type(_coconut_match_temp_126) is EnumKind and _coconut.len(_coconut_match_temp_126) == 2 else _coconut_match_data_fields(_coconut_match_temp_126, EnumKind, 'EnumKind', 2)  #716 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_127  #716 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #716 (line in Coconut source)
                        if not _coconut_match_kwargs:  #716 (line in Coconut source)
                            _coconut_match_check_10 = True  #716 (line in Coconut source)
            if _coconut_match_check_10:  #716 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #716 (line in Coconut source)

                return fields[-1]  #716 (line in Coconut source)

        if not _coconut_match_check_10:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #717 (line in Coconut source)
            if _coconut_match_args_len == 2:  #717 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[1]  #717 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_129, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_129, _coconut.list) or _coconut.isinstance(_coconut_match_temp_129, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_129, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_129) == 1):  #717 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_129[0]  #717 (line in Coconut source)
                    if not _coconut_match_kwargs:  #717 (line in Coconut source)
                        _coconut_match_check_10 = True  #717 (line in Coconut source)
            if _coconut_match_check_10:  #717 (line in Coconut source)
                field = _coconut_match_set_name_field  #717 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_129, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_129, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_129, _coconut.str_like_types)):  #717 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [field])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #717 (line in Coconut source)

                return field  #717 (line in Coconut source)

        if not _coconut_match_check_10:  #718 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #718 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("fields" in _coconut_match_kwargs)):  #718 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fields")  #718 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_130  #718 (line in Coconut source)
                if not _coconut_match_kwargs:  #718 (line in Coconut source)
                    _coconut_match_check_10 = True  #718 (line in Coconut source)
            if _coconut_match_check_10:  #718 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #718 (line in Coconut source)

                return _coconut_tail_call_of(LengthDelimitedField)(b"".join(map(_Decode.from_bytes, fields)))  #718 (line in Coconut source)



        if _coconut_match_check_10 is False:  #712 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _together', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)




@_coconut_tco  #721 (line in Coconut source)
def _get_field(  #721 (line in Coconut source)
    spec: Spec,  #722 (line in Coconut source)
    all_fields: T.List[(_coconut.typing.Tuple[int, ParsedField])],  #723 (line in Coconut source)
    by_number: T.Mapping[int, T.Any]  #724 (line in Coconut source)
    ) -> T.Any:  #725 (line in Coconut source)
    _coconut_case_match_to_7 = spec.shape  #726 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #727 (line in Coconut source)
    if TYPE_CHECKING:  #727 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #727 (line in Coconut source)
        _coconut_match_set_name_options = _coconut.unmatched  #727 (line in Coconut source)
        _coconut_match_set_name_wraps = _coconut.unmatched  #727 (line in Coconut source)
        options = _coconut.unmatched  #727 (line in Coconut source)
        wraps = _coconut.unmatched  #727 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Alternatives):  #727 (line in Coconut source)
        _coconut_match_temp_131 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Alternatives and _coconut.len(_coconut_case_match_to_7) == 2 else _coconut_match_data_fields(_coconut_case_match_to_7, Alternatives, 'Alternatives', 2)  #727 (line in Coconut source)
        if _coconut_match_temp_131 is not None:  #727 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_match_temp_131[0]  #727 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut_match_temp_131[1]  #727 (line in Coconut source)
            _coconut_case_match_check_7 = True  #727 (line in Coconut source)
    if _coconut_case_match_check_7:  #727 (line in Coconut source)
        options = _coconut_match_set_name_options  #727 (line in Coconut source)
        wraps = _coconut_match_set_name_wraps  #727 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #727 (line in Coconut source)
        return _coconut_tail_call_of(_get_option)(options, wraps, all_fields)  #727 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #728 (line in Coconut source)
        if TYPE_CHECKING:  #728 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #728 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_7, Alternatives)  #728 (line in Coconut source)
            _coconut_match_set_name_shape = _coconut.unmatched  #728 (line in Coconut source)
            shape = _coconut.unmatched  #728 (line in Coconut source)
        _coconut_match_set_name_shape = _coconut_case_match_to_7  #728 (line in Coconut source)
        _coconut_case_match_check_7 = True  #728 (line in Coconut source)
        if _coconut_case_match_check_7:  #728 (line in Coconut source)
            shape = _coconut_match_set_name_shape  #728 (line in Coconut source)
        if _coconut_case_match_check_7 and not (spec.number not in by_number):  #728 (line in Coconut source)
            _coconut_case_match_check_7 = False  #728 (line in Coconut source)

        if _coconut_case_match_check_7 is True:  #728 (line in Coconut source)
            if TYPE_CHECKING:  #728 (line in Coconut source)
                assert spec.number not in by_number  #728 (line in Coconut source)
            return _coconut_tail_call_of(default_of)(shape)  #728 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #729 (line in Coconut source)
        if TYPE_CHECKING:  #729 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #729 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #729 (line in Coconut source)
            kind = _coconut.unmatched  #729 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, One):  #729 (line in Coconut source)
            _coconut_match_temp_132 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is One and _coconut.len(_coconut_case_match_to_7) == 1 else _coconut_match_data_fields(_coconut_case_match_to_7, One, 'One', 1)  #729 (line in Coconut source)
            if _coconut_match_temp_132 is not None:  #729 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_132[0]  #729 (line in Coconut source)
                _coconut_case_match_check_7 = True  #729 (line in Coconut source)
        if _coconut_case_match_check_7:  #729 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #729 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #729 (line in Coconut source)
            return _coconut_tail_call_of(_get)(kind, _together(kind, by_number[spec.number]))  #729 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #730 (line in Coconut source)
        if TYPE_CHECKING:  #730 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #730 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #730 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut.unmatched  #730 (line in Coconut source)
            kind = _coconut.unmatched  #730 (line in Coconut source)
            wraps = _coconut.unmatched  #730 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Perhaps):  #730 (line in Coconut source)
            _coconut_match_temp_133 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Perhaps and _coconut.len(_coconut_case_match_to_7) == 2 else _coconut_match_data_fields(_coconut_case_match_to_7, Perhaps, 'Perhaps', 2)  #730 (line in Coconut source)
            if _coconut_match_temp_133 is not None:  #730 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_133[0]  #730 (line in Coconut source)
                _coconut_match_set_name_wraps = _coconut_match_temp_133[1]  #730 (line in Coconut source)
                _coconut_case_match_check_7 = True  #730 (line in Coconut source)
        if _coconut_case_match_check_7:  #730 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #730 (line in Coconut source)
            wraps = _coconut_match_set_name_wraps  #730 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #730 (line in Coconut source)
            return _coconut_tail_call_of((Just if wraps else ident))(  #730 (line in Coconut source)
                _get(kind, _together(kind, by_number[spec.number])))  #731 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #733 (line in Coconut source)
        if TYPE_CHECKING:  #733 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #733 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #733 (line in Coconut source)
            _coconut_match_set_name_back = _coconut.unmatched  #733 (line in Coconut source)
            kind = _coconut.unmatched  #733 (line in Coconut source)
            back = _coconut.unmatched  #733 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Many):  #733 (line in Coconut source)
            _coconut_match_temp_134 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Many and _coconut.len(_coconut_case_match_to_7) == 3 else _coconut_match_data_fields(_coconut_case_match_to_7, Many, 'Many', 3)  #733 (line in Coconut source)
            if _coconut_match_temp_134 is not None:  #733 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_134[0]  #733 (line in Coconut source)
                _coconut_match_set_name_back = _coconut_match_temp_134[2]  #733 (line in Coconut source)
                _coconut_case_match_check_7 = True  #733 (line in Coconut source)
        if _coconut_case_match_check_7:  #733 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #733 (line in Coconut source)
            back = _coconut_match_set_name_back  #733 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #733 (line in Coconut source)
            return _coconut_tail_call_of(back)([  #733 (line in Coconut source)
                x for field in by_number[spec.number] for x in _many(kind, field)])  #734 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #736 (line in Coconut source)
        if TYPE_CHECKING:  #736 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #736 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #736 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #736 (line in Coconut source)
            key = _coconut.unmatched  #736 (line in Coconut source)
            value = _coconut.unmatched  #736 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Table):  #736 (line in Coconut source)
            _coconut_match_temp_135 = _coconut_case_match_to_7 if _coconut_type(_coconut_case_match_to_7) is Table and _coconut.len(_coconut_case_match_to_7) == 2 else _coconut_match_data_fields(_coconut_case_match_to_7, Table, 'Table', 2)  #736 (line in Coconut source)
            if _coconut_match_temp_135 is not None:  #736 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_135[0]  #736 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_135[1]  #736 (line in Coconut source)
                _coconut_case_match_check_7 = True  #736 (line in Coconut source)
        if _coconut_case_match_check_7:  #736 (line in Coconut source)
            key = _coconut_match_set_name_key  #736 (line in Coconut source)
            value = _coconut_match_set_name_value  #736 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #736 (line in Coconut source)
            return _coconut_tail_call_of(frozendict)([  #736 (line in Coconut source)
                _embedded(_coconut_partial(_entry, key, value), _Decode.from_bytes(field))  #737 (line in Coconut source)
                for field in by_number[spec.number]])  #738 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #726 (line in Coconut source)
        if TYPE_CHECKING:  #726 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #726 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Alternatives) or _coconut.isinstance(_coconut_case_match_to_7, One) or _coconut.isinstance(_coconut_case_match_to_7, Perhaps) or _coconut.isinstance(_coconut_case_match_to_7, Many) or _coconut.isinstance(_coconut_case_match_to_7, Table):  #726 (line in Coconut source)
                _coconut.match_already_handled()  #726 (line in Coconut source)
            else:  #726 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #726 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #726 (line in Coconut source)

    raise _coconut_MatchError('match spec.shape:', _coconut_case_match_to_7)  #726 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_field)  #721 (line in Coconut source)


def _entry(  #742 (line in Coconut source)
    key: Kind,  #743 (line in Coconut source)
    value: Kind,  #744 (line in Coconut source)
    fields: T.List[(_coconut.typing.Tuple[int, ParsedField])]) -> (  #745 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #746 (line in Coconut source)
    _coconut_where_parts_1 = dict(fields)  #748 (line in Coconut source)
    _coconut_where_found_0 = lambda i, kind: _get(kind, _coconut_where_parts_1[i]) if i in _coconut_where_parts_1 else default_value(kind)  #749 (line in Coconut source)


    return (_coconut_where_found_0(1, key), _coconut_where_found_0(2, value))  #747 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #742 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def _get_option(  #752 (line in Coconut source)
    options: T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...],  #753 (line in Coconut source)
    wraps: bool,  #754 (line in Coconut source)
    fields: T.List[(_coconut.typing.Tuple[int, ParsedField])]  #755 (line in Coconut source)
    ) -> T.Any:  #756 (line in Coconut source)
    """Whichever of a oneof's fields is the last one."""  #757 (line in Coconut source)
    by_number = {  #758 (line in Coconut source)
        spec.number: (con, T.cast(T.Any, spec.shape).kind) for con, spec in options}  #759 (line in Coconut source)
    there = [(n, field) for n, field in fields if n in by_number]  #761 (line in Coconut source)
    if not there:  #762 (line in Coconut source)
        return nothing if wraps else None  #763 (line in Coconut source)
    last = there[-1][0]  #764 (line in Coconut source)
    con, kind = by_number[last]  #765 (line in Coconut source)
    made = con(_get(kind, _together(kind, [field for n, field in there if n == last])))  #766 (line in Coconut source)
    if wraps:  #767 (line in Coconut source)
        return _coconut_tail_call_of(Just)(made)  #767 (line in Coconut source)
    return made  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_option)  #752 (line in Coconut source)


@_coconut_tco  #770 (line in Coconut source)
def _message_from(tp: T.Any, fields: T.List[(_coconut.typing.Tuple[int, ParsedField])]) -> T.Any:  #770 (line in Coconut source)
    origin = type_parts(tp)[0]  #771 (line in Coconut source)
    if (defines)(origin, "__decodeMessage__"):  #772 (line in Coconut source)
        return _coconut_tail_call_of(method(origin, "__decodeMessage__"))(  #773 (line in Coconut source)
            b"".join([_raw(*field) for field in fields]))  #774 (line in Coconut source)
    by_number = collectby(_coconut.operator.itemgetter((0)), fields, value_func=_coconut.operator.itemgetter((1)))  #776 (line in Coconut source)
    return _coconut_tail_call_of(origin)(**{  #777 (line in Coconut source)
        spec.attribute: _get_field(spec, fields, by_number) for spec in specs_of(tp)})  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_from)  #770 (line in Coconut source)


if TYPE_CHECKING:  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    def _raw(number: int, field: ParsedField) -> bytes:  #782 (line in Coconut source)
        """A field's bytes again."""  #782 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #782 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(_Decode.VarintField, 1)[0] or _Decode.VarintField) or _coconut.isinstance(field, _coconut.unhandled_data_type(_Decode.Fixed32Field, 1)[0] or _Decode.Fixed32Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(_Decode.Fixed64Field, 1)[0] or _Decode.Fixed64Field) or _coconut.isinstance(field, _coconut.unhandled_data_type(_Decode.LengthDelimitedField, 1)[0] or _Decode.LengthDelimitedField):  #782 (line in Coconut source)
                pass  #782 (line in Coconut source)
            else:  #782 (line in Coconut source)
                _coconut.match_must_be_total(field)  #782 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _Decode.VarintField, '_Decode.VarintField', 1)  # type: _coconut_matched_fields  #785 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _Decode.Fixed32Field, '_Decode.Fixed32Field', 1)  # type: _coconut_matched_fields  #786 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _Decode.Fixed64Field, '_Decode.Fixed64Field', 1)  # type: _coconut_matched_fields  #787 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _Decode.LengthDelimitedField, '_Decode.LengthDelimitedField', 1)  # type: _coconut_matched_fields  #788 (line in Coconut source)
        if _coconut.isinstance(field, _Decode.VarintField):  #785 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(_Decode.VarintField)(field))[0]  #785 (line in Coconut source)
            return fieldHeader(number, "Varint") + varint(n)  #785 (line in Coconut source)
        if _coconut.isinstance(field, _Decode.Fixed32Field):  #786 (line in Coconut source)
            _coconut_case_bs_0 = _coconut.data_fields_tuple(_coconut.fields_of(_Decode.Fixed32Field)(field))[0]  #786 (line in Coconut source)
            return fieldHeader(number, "Fixed32") + _coconut_case_bs_0  #786 (line in Coconut source)
        if _coconut.isinstance(field, _Decode.Fixed64Field):  #787 (line in Coconut source)
            _coconut_case_bs_1 = _coconut.data_fields_tuple(_coconut.fields_of(_Decode.Fixed64Field)(field))[0]  #787 (line in Coconut source)
            return fieldHeader(number, "Fixed64") + _coconut_case_bs_1  #787 (line in Coconut source)
        if _coconut.isinstance(field, _Decode.LengthDelimitedField):  #788 (line in Coconut source)
            _coconut_case_bs_2 = _coconut.data_fields_tuple(_coconut.fields_of(_Decode.LengthDelimitedField)(field))[0]  #788 (line in Coconut source)
            return byteString(number, _coconut_case_bs_2)  #788 (line in Coconut source)


        raise _coconut.NotImplementedError  #782 (line in Coconut source)
else:  #782 (line in Coconut source)
    @_coconut_tco  #782 (line in Coconut source)
    @_coconut_match_params('2 number, field', {"number": 'int', "field": 'ParsedField', "return": 'bytes'})  #782 (line in Coconut source)
    def _raw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #782 (line in Coconut source)
        """A field's bytes again."""  #782 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #782 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #782 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #782 (line in Coconut source)
        if not _coconut_match_check_11:  #785 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("number" not in _coconut_match_kwargs):  #785 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_args[0]  #785 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1]  #785 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_136, _Decode.VarintField):  #785 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_fields(_coconut_match_temp_136, _Decode.VarintField, '_Decode.VarintField', 1)  # type: _coconut_matched_fields  #785 (line in Coconut source)
                    if _coconut_match_temp_137 is not None:  #785 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_137[0]  #785 (line in Coconut source)
                        if not _coconut_match_kwargs:  #785 (line in Coconut source)
                            _coconut_match_check_11 = True  #785 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_137 is None:  #785 (line in Coconut source)
                        _coconut_match_check_11 = None  #785 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_136, _Decode.VarintField, '_Decode.VarintField', 1, ())  #785 (line in Coconut source)
            if _coconut_match_check_11:  #785 (line in Coconut source)
                number = _coconut_match_set_name_number  #785 (line in Coconut source)
                n = _coconut_match_set_name_n  #785 (line in Coconut source)

                return fieldHeader(number, "Varint") + varint(n)  #785 (line in Coconut source)

        if not _coconut_match_check_11:  #786 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("number" not in _coconut_match_kwargs):  #786 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_args[0]  #786 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #786 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_138, _Decode.Fixed32Field):  #786 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_fields(_coconut_match_temp_138, _Decode.Fixed32Field, '_Decode.Fixed32Field', 1)  # type: _coconut_matched_fields  #786 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #786 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_139[0]  #786 (line in Coconut source)
                        if not _coconut_match_kwargs:  #786 (line in Coconut source)
                            _coconut_match_check_11 = True  #786 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_139 is None:  #786 (line in Coconut source)
                        _coconut_match_check_11 = None  #786 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_138, _Decode.Fixed32Field, '_Decode.Fixed32Field', 1, ())  #786 (line in Coconut source)
            if _coconut_match_check_11:  #786 (line in Coconut source)
                number = _coconut_match_set_name_number  #786 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #786 (line in Coconut source)

                return fieldHeader(number, "Fixed32") + bs  #786 (line in Coconut source)

        if not _coconut_match_check_11:  #787 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("number" not in _coconut_match_kwargs):  #787 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_args[0]  #787 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1]  #787 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_140, _Decode.Fixed64Field):  #787 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_140, _Decode.Fixed64Field, '_Decode.Fixed64Field', 1)  # type: _coconut_matched_fields  #787 (line in Coconut source)
                    if _coconut_match_temp_141 is not None:  #787 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_141[0]  #787 (line in Coconut source)
                        if not _coconut_match_kwargs:  #787 (line in Coconut source)
                            _coconut_match_check_11 = True  #787 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_141 is None:  #787 (line in Coconut source)
                        _coconut_match_check_11 = None  #787 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_140, _Decode.Fixed64Field, '_Decode.Fixed64Field', 1, ())  #787 (line in Coconut source)
            if _coconut_match_check_11:  #787 (line in Coconut source)
                number = _coconut_match_set_name_number  #787 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #787 (line in Coconut source)

                return fieldHeader(number, "Fixed64") + bs  #787 (line in Coconut source)

        if not _coconut_match_check_11:  #788 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("number" not in _coconut_match_kwargs):  #788 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_args[0]  #788 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1]  #788 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_142, _Decode.LengthDelimitedField):  #788 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, _Decode.LengthDelimitedField, '_Decode.LengthDelimitedField', 1)  # type: _coconut_matched_fields  #788 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #788 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_143[0]  #788 (line in Coconut source)
                        if not _coconut_match_kwargs:  #788 (line in Coconut source)
                            _coconut_match_check_11 = True  #788 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_143 is None:  #788 (line in Coconut source)
                        _coconut_match_check_11 = None  #788 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_142, _Decode.LengthDelimitedField, '_Decode.LengthDelimitedField', 1, ())  #788 (line in Coconut source)
            if _coconut_match_check_11:  #788 (line in Coconut source)
                number = _coconut_match_set_name_number  #788 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #788 (line in Coconut source)

                return _coconut_tail_call_of(byteString)(number, bs)  #788 (line in Coconut source)



        if not _coconut_match_check_11:  #782 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _raw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_0)  #782 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #791 (line in Coconut source)

@_coconut_tco  #794 (line in Coconut source)
def fromByteString(tp: TypeForm[_coconut_typevar_A_2], bs: bytes) -> Either[ParseError, _coconut_typevar_A_2]:  #791 (line in Coconut source)
    """
    fromByteString :: Message a => ByteString -> Either ParseError a
    """  #794 (line in Coconut source)
    try:  #795 (line in Coconut source)
        return Right(_message_from(tp, list(wire_fields(bs))))  #796 (line in Coconut source)
    except ParseError as problem:  #797 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problem)  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromByteString)  #791 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #801 (line in Coconut source)

@_coconut_tco  #804 (line in Coconut source)
def fromB64(tp: TypeForm[_coconut_typevar_A_3], bs: bytes) -> Either[ParseError, _coconut_typevar_A_3]:  #801 (line in Coconut source)
    """
    fromB64 :: Message a => ByteString -> Either ParseError a
    """  #804 (line in Coconut source)
    return _coconut_tail_call_of(fromByteString)(tp, _b64decode(bs + b"=" * (-len(bs) % 4)))  #805 (line in Coconut source)


# .proto files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromB64)  #801 (line in Coconut source)


if TYPE_CHECKING:  #811 (line in Coconut source)
    @_coconut_tco  #811 (line in Coconut source)
    def _prim_type(kind: Kind) -> DotProtoPrimType:  #811 (line in Coconut source)
        """What a value's type is called."""  #811 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #811 (line in Coconut source)
            if _coconut.isinstance(kind, Scalar) or _coconut.isinstance(kind, EnumKind) or _coconut.isinstance(kind, MessageKind) or _coconut.isinstance(kind, TimestampKind) or _coconut.isinstance(kind, DurationKind) or _coconut.isinstance(kind, WrapperKind):  #811 (line in Coconut source)
                pass  #811 (line in Coconut source)
            else:  #811 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #811 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #814 (line in Coconut source)
            prim = kind.prim  #814 (line in Coconut source)
            return prim  #814 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #815 (line in Coconut source)
            _coconut_case_tp_9 = kind.tp  #815 (line in Coconut source)
            return Named(identifier(nameOf(_coconut_case_tp_9)))  #815 (line in Coconut source)
        if _coconut.isinstance(kind, MessageKind):  #816 (line in Coconut source)
            _coconut_case_tp_10 = kind.tp  #816 (line in Coconut source)
            return Named(identifier(nameOf(_coconut_case_tp_10)))  #816 (line in Coconut source)
        if _coconut.isinstance(kind, TimestampKind):  #817 (line in Coconut source)
            return Named(identifier("google.protobuf.Timestamp"))  #817 (line in Coconut source)
        if _coconut.isinstance(kind, DurationKind):  #818 (line in Coconut source)
            return Named(identifier("google.protobuf.Duration"))  #818 (line in Coconut source)
        if _coconut.isinstance(kind, WrapperKind):  #819 (line in Coconut source)
            inner = kind.inner  #819 (line in Coconut source)
            _coconut_where_name_0 = type(_prim_type(inner)).__name__  #820 (line in Coconut source)


            return Named(identifier(f"google.protobuf.{_coconut_where_name_0}Value"))  #819 (line in Coconut source)

        raise _coconut.NotImplementedError  #811 (line in Coconut source)
else:  #811 (line in Coconut source)
    @_coconut_tco  #811 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'Kind', "return": 'DotProtoPrimType'})  #811 (line in Coconut source)
    def _prim_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #811 (line in Coconut source)
        """What a value's type is called."""  #811 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #811 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #811 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #811 (line in Coconut source)
        if not _coconut_match_check_12:  #814 (line in Coconut source)
            if _coconut_match_args_len == 1:  #814 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[0]  #814 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_144, Scalar):  #814 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_temp_144 if _coconut_type(_coconut_match_temp_144) is Scalar and _coconut.len(_coconut_match_temp_144) == 2 else _coconut_match_data_fields(_coconut_match_temp_144, Scalar, 'Scalar', 2)  #814 (line in Coconut source)
                    if _coconut_match_temp_145 is not None:  #814 (line in Coconut source)
                        _coconut_match_set_name_prim = _coconut_match_temp_145[0]  #814 (line in Coconut source)
                        if not _coconut_match_kwargs:  #814 (line in Coconut source)
                            _coconut_match_check_12 = True  #814 (line in Coconut source)
            if _coconut_match_check_12:  #814 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #814 (line in Coconut source)

                return prim  #814 (line in Coconut source)

        if not _coconut_match_check_12:  #815 (line in Coconut source)
            if _coconut_match_args_len == 1:  #815 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0]  #815 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_146, EnumKind):  #815 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_temp_146 if _coconut_type(_coconut_match_temp_146) is EnumKind and _coconut.len(_coconut_match_temp_146) == 2 else _coconut_match_data_fields(_coconut_match_temp_146, EnumKind, 'EnumKind', 2)  #815 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #815 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_147[0]  #815 (line in Coconut source)
                        if not _coconut_match_kwargs:  #815 (line in Coconut source)
                            _coconut_match_check_12 = True  #815 (line in Coconut source)
            if _coconut_match_check_12:  #815 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #815 (line in Coconut source)

                return _coconut_tail_call_of(Named)(identifier(nameOf(tp)))  #815 (line in Coconut source)

        if not _coconut_match_check_12:  #816 (line in Coconut source)
            if _coconut_match_args_len == 1:  #816 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #816 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_148, MessageKind):  #816 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_temp_148 if _coconut_type(_coconut_match_temp_148) is MessageKind and _coconut.len(_coconut_match_temp_148) == 1 else _coconut_match_data_fields(_coconut_match_temp_148, MessageKind, 'MessageKind', 1)  #816 (line in Coconut source)
                    if _coconut_match_temp_149 is not None:  #816 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_149[0]  #816 (line in Coconut source)
                        if not _coconut_match_kwargs:  #816 (line in Coconut source)
                            _coconut_match_check_12 = True  #816 (line in Coconut source)
            if _coconut_match_check_12:  #816 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #816 (line in Coconut source)

                return _coconut_tail_call_of(Named)(identifier(nameOf(tp)))  #816 (line in Coconut source)

        if not _coconut_match_check_12:  #817 (line in Coconut source)
            if _coconut_match_args_len == 1:  #817 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #817 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_150, TimestampKind):  #817 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_temp_150 if _coconut_type(_coconut_match_temp_150) is TimestampKind and _coconut.len(_coconut_match_temp_150) == 0 else _coconut_match_data_fields(_coconut_match_temp_150, TimestampKind, 'TimestampKind', 0)  #817 (line in Coconut source)
                    if _coconut_match_temp_151 is not None:  #817 (line in Coconut source)
                        if not _coconut_match_kwargs:  #817 (line in Coconut source)
                            _coconut_match_check_12 = True  #817 (line in Coconut source)
            if _coconut_match_check_12:  #817 (line in Coconut source)

                return _coconut_tail_call_of(Named)(identifier("google.protobuf.Timestamp"))  #817 (line in Coconut source)

        if not _coconut_match_check_12:  #818 (line in Coconut source)
            if _coconut_match_args_len == 1:  #818 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0]  #818 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, DurationKind):  #818 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_temp_152 if _coconut_type(_coconut_match_temp_152) is DurationKind and _coconut.len(_coconut_match_temp_152) == 0 else _coconut_match_data_fields(_coconut_match_temp_152, DurationKind, 'DurationKind', 0)  #818 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #818 (line in Coconut source)
                        if not _coconut_match_kwargs:  #818 (line in Coconut source)
                            _coconut_match_check_12 = True  #818 (line in Coconut source)
            if _coconut_match_check_12:  #818 (line in Coconut source)

                return _coconut_tail_call_of(Named)(identifier("google.protobuf.Duration"))  #818 (line in Coconut source)

        if not _coconut_match_check_12:  #819 (line in Coconut source)
            if _coconut_match_args_len == 1:  #819 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[0]  #819 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_154, WrapperKind):  #819 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_temp_154 if _coconut_type(_coconut_match_temp_154) is WrapperKind and _coconut.len(_coconut_match_temp_154) == 1 else _coconut_match_data_fields(_coconut_match_temp_154, WrapperKind, 'WrapperKind', 1)  #819 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #819 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_155[0]  #819 (line in Coconut source)
                        if not _coconut_match_kwargs:  #819 (line in Coconut source)
                            _coconut_match_check_12 = True  #819 (line in Coconut source)
            if _coconut_match_check_12:  #819 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #819 (line in Coconut source)

                _coconut_where_name_0 = type(_prim_type(inner)).__name__  #820 (line in Coconut source)


                return _coconut_tail_call_of(Named)(identifier(f"google.protobuf.{_coconut_where_name_0}Value"))  #819 (line in Coconut source)


        if _coconut_match_check_12 is False:  #811 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prim_type', _coconut_match_args, _coconut_match_kwargs)  #811 (line in Coconut source)




if TYPE_CHECKING:  #823 (line in Coconut source)
    @_coconut_tco  #823 (line in Coconut source)
    def _dot_proto_type(shape: Shape) -> T.Any:  #823 (line in Coconut source)

        if _coconut.isinstance(shape, Perhaps) and _coconut.isinstance(shape.kind, Scalar) and _coconut.bool():  #825 (line in Coconut source)
            prim = shape.kind.prim  #825 (line in Coconut source)
            return Optional(prim)  #825 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps) and _coconut.isinstance(shape.kind, EnumKind) and _coconut.bool():  #826 (line in Coconut source)
            tp = shape.kind.tp  #826 (line in Coconut source)
            return Optional(_prim_type(EnumKind(tp, True)))  #826 (line in Coconut source)
        if _coconut.isinstance(shape, Many):  #827 (line in Coconut source)
            kind = shape.kind  #827 (line in Coconut source)
            return Repeated(_prim_type(kind))  #827 (line in Coconut source)
        if _coconut.isinstance(shape, Table):  #828 (line in Coconut source)
            key = shape.key  #828 (line in Coconut source)
            value = shape.value  #828 (line in Coconut source)
            return Map(_prim_type(key), _prim_type(value))  #828 (line in Coconut source)
        return Prim(_prim_type(T.cast(T.Any, shape).kind))  #829 (line in Coconut source)


else:  #823 (line in Coconut source)
    @_coconut_tco  #823 (line in Coconut source)
    @_coconut_match_params('0 shape', {"shape": 'Shape', "return": 'T.Any'})  #823 (line in Coconut source)
    def _dot_proto_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #823 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #823 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #823 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #823 (line in Coconut source)
        if not _coconut_match_check_13:  #825 (line in Coconut source)
            if not TYPE_CHECKING:  #825 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Perhaps)) if _coconut_match_args_len == 1 else False  #825 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #825 (line in Coconut source)
                if _coconut_match_args_len == 1:  #825 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_match_args[0]  #825 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_156, Perhaps)):  #825 (line in Coconut source)
                        _coconut_match_temp_157 = _coconut_match_temp_156 if _coconut_type(_coconut_match_temp_156) is Perhaps and _coconut.len(_coconut_match_temp_156) == 2 else _coconut_match_data_fields(_coconut_match_temp_156, Perhaps, 'Perhaps', 2)  #825 (line in Coconut source)
                        if _coconut_match_temp_157 is not None:  #825 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut_match_temp_157[0]  #825 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_158, Scalar):  #825 (line in Coconut source)
                                _coconut_match_temp_159 = _coconut_match_temp_158 if _coconut_type(_coconut_match_temp_158) is Scalar and _coconut.len(_coconut_match_temp_158) == 2 else _coconut_match_data_fields(_coconut_match_temp_158, Scalar, 'Scalar', 2)  #825 (line in Coconut source)
                                if _coconut_match_temp_159 is not None:  #825 (line in Coconut source)
                                    _coconut_match_set_name_prim = _coconut_match_temp_159[0]  #825 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #825 (line in Coconut source)
                                        _coconut_match_check_13 = True  #825 (line in Coconut source)
                if _coconut_match_check_13:  #825 (line in Coconut source)
                    prim = _coconut_match_set_name_prim  #825 (line in Coconut source)

                    return _coconut_tail_call_of(Optional)(prim)  #825 (line in Coconut source)

        if not _coconut_match_check_13:  #826 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #826 (line in Coconut source)
                if _coconut_match_args_len == 1:  #826 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_args[0]  #826 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_160, Perhaps)):  #826 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_match_temp_160 if _coconut_type(_coconut_match_temp_160) is Perhaps and _coconut.len(_coconut_match_temp_160) == 2 else _coconut_match_data_fields(_coconut_match_temp_160, Perhaps, 'Perhaps', 2)  #826 (line in Coconut source)
                        if _coconut_match_temp_161 is not None:  #826 (line in Coconut source)
                            _coconut_match_temp_162 = _coconut_match_temp_161[0]  #826 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_162, EnumKind):  #826 (line in Coconut source)
                                _coconut_match_temp_163 = _coconut_match_temp_162 if _coconut_type(_coconut_match_temp_162) is EnumKind and _coconut.len(_coconut_match_temp_162) == 2 else _coconut_match_data_fields(_coconut_match_temp_162, EnumKind, 'EnumKind', 2)  #826 (line in Coconut source)
                                if _coconut_match_temp_163 is not None:  #826 (line in Coconut source)
                                    _coconut_match_set_name_tp = _coconut_match_temp_163[0]  #826 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #826 (line in Coconut source)
                                        _coconut_match_check_13 = True  #826 (line in Coconut source)
                if _coconut_match_check_13:  #826 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #826 (line in Coconut source)

                    return _coconut_tail_call_of(Optional)(_prim_type(EnumKind(tp, True)))  #826 (line in Coconut source)

        if not _coconut_match_check_13:  #827 (line in Coconut source)
            if _coconut_match_args_len == 1:  #827 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[0]  #827 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_164, Many):  #827 (line in Coconut source)
                    _coconut_match_temp_165 = _coconut_match_temp_164 if _coconut_type(_coconut_match_temp_164) is Many and _coconut.len(_coconut_match_temp_164) == 3 else _coconut_match_data_fields(_coconut_match_temp_164, Many, 'Many', 3)  #827 (line in Coconut source)
                    if _coconut_match_temp_165 is not None:  #827 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_165[0]  #827 (line in Coconut source)
                        if not _coconut_match_kwargs:  #827 (line in Coconut source)
                            _coconut_match_check_13 = True  #827 (line in Coconut source)
            if _coconut_match_check_13:  #827 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #827 (line in Coconut source)

                return _coconut_tail_call_of(Repeated)(_prim_type(kind))  #827 (line in Coconut source)

        if not _coconut_match_check_13:  #828 (line in Coconut source)
            if _coconut_match_args_len == 1:  #828 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[0]  #828 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_166, Table):  #828 (line in Coconut source)
                    _coconut_match_temp_167 = _coconut_match_temp_166 if _coconut_type(_coconut_match_temp_166) is Table and _coconut.len(_coconut_match_temp_166) == 2 else _coconut_match_data_fields(_coconut_match_temp_166, Table, 'Table', 2)  #828 (line in Coconut source)
                    if _coconut_match_temp_167 is not None:  #828 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_167[0]  #828 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_167[1]  #828 (line in Coconut source)
                        if not _coconut_match_kwargs:  #828 (line in Coconut source)
                            _coconut_match_check_13 = True  #828 (line in Coconut source)
            if _coconut_match_check_13:  #828 (line in Coconut source)
                key = _coconut_match_set_name_key  #828 (line in Coconut source)
                value = _coconut_match_set_name_value  #828 (line in Coconut source)

                return _coconut_tail_call_of(Map)(_prim_type(key), _prim_type(value))  #828 (line in Coconut source)

        if not _coconut_match_check_13:  #829 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shape" in _coconut_match_kwargs)):  #829 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shape")  #829 (line in Coconut source)
                _coconut_match_set_name_shape = _coconut_match_temp_168  #829 (line in Coconut source)
                if not _coconut_match_kwargs:  #829 (line in Coconut source)
                    _coconut_match_check_13 = True  #829 (line in Coconut source)
            if _coconut_match_check_13:  #829 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #829 (line in Coconut source)

                return _coconut_tail_call_of(Prim)(_prim_type(T.cast(T.Any, shape).kind))  #829 (line in Coconut source)



        if _coconut_match_check_13 is False:  #823 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dot_proto_type', _coconut_match_args, _coconut_match_kwargs)  #823 (line in Coconut source)




@_coconut_tco  #832 (line in Coconut source)
def _dot_proto_field(spec: Spec) -> DotProtoField:  #832 (line in Coconut source)
    _coconut_where_options_0 = (  #840 (line in Coconut source)
        DotProtoOption(Single("packed"), BoolLit(False)),  #841 (line in Coconut source)
        ) if (_coconut.isinstance)(spec.shape, Many) and _can_pack(spec.shape.kind) and (  #842 (line in Coconut source)
        not spec.shape.packed  #843 (line in Coconut source)
        ) else ()  #844 (line in Coconut source)


    return _coconut_tail_call_of(DotProtoField)(  #833 (line in Coconut source)
        spec.number,  #834 (line in Coconut source)
        _dot_proto_type(spec.shape),  #835 (line in Coconut source)
        Single(spec.name),  #836 (line in Coconut source)
        _coconut_where_options_0,  #837 (line in Coconut source)
        spec.info.comment)  #838 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot_proto_field)  #832 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def message(tp: T.Any) -> DotProtoDefinition:  #847 (line in Coconut source)
    """
    message :: (Message a, Named a) => Proxy a -> DotProtoDefinition
    """  #850 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #859 (line in Coconut source)


    return _coconut_tail_call_of(DotProtoMessage)(_naming(_coconut_where_origin_0).comment, identifier(nameOf(tp)), tuple(  #851 (line in Coconut source)
        (DotProtoMessageOneOf(  #852 (line in Coconut source)
            Single(spec.name),  #853 (line in Coconut source)
            tuple((_dot_proto_field(option) for _, option in spec.shape.options))  #854 (line in Coconut source)
        ) if (_coconut.isinstance)(spec.shape, Alternatives)  #855 (line in Coconut source)
        else DotProtoMessageField(_dot_proto_field(spec))  #856 (line in Coconut source)
        for spec in specs_of(tp))))  #857 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(message)  #847 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def enum(tp: T.Any) -> DotProtoDefinition:  #862 (line in Coconut source)
    """
    enum :: (Finite e, Named e) => Proxy e -> DotProtoDefinition
    """  #865 (line in Coconut source)
    return _coconut_tail_call_of(DotProtoEnum)(_naming(tp).comment, identifier(nameOf(tp)), tuple(  #866 (line in Coconut source)
        (DotProtoEnumField(Single(name), n) for name, n in enumerate_(tp))))  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #862 (line in Coconut source)


def definitions(tp: T.Any) -> T.List[DotProtoDefinition]:  #871 (line in Coconut source)
    """A message, and every other message and enum that it needs."""  #872 (line in Coconut source)
    return [enum(x) if is_enum(x) else message(x) for x in _needed((), tp)]  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(definitions)  #871 (line in Coconut source)


def _needed(before: T.Tuple[T.Any, ...], tp: T.Any) -> T.Tuple[T.Any, ...]:  #876 (line in Coconut source)
    return before if tp in before else reduce(  #877 (line in Coconut source)
        _needed, () if is_enum(tp) else _inside(tp), (*before, tp))  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed)  #876 (line in Coconut source)


def _inside(tp: T.Any) -> T.List[T.Any]:  #882 (line in Coconut source)
    return [x for spec in specs_of(tp) for x in _types_in(spec.shape)]  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #882 (line in Coconut source)


if TYPE_CHECKING:  #886 (line in Coconut source)
    @_coconut_tco  #886 (line in Coconut source)
    def _types_in(shape: Shape) -> T.List[T.Any]:  #886 (line in Coconut source)

        if _coconut.isinstance(shape, Alternatives):  #889 (line in Coconut source)
            options = shape.options  #888 (line in Coconut source)
            return [x for _, spec in options for x in _types_in(spec.shape)]  #889 (line in Coconut source)
        if _coconut.isinstance(shape, Table):  #891 (line in Coconut source)
            value = shape.value  #891 (line in Coconut source)
            return _types_in(One(value))  #891 (line in Coconut source)
        _coconut_case_match_to_8 = T.cast(T.Any, shape).kind  #892 (line in Coconut source)
        _coconut_case_match_check_8 = False  # type: _coconut.bool  #894 (line in Coconut source)
        if TYPE_CHECKING:  #894 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #894 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut.unmatched  #894 (line in Coconut source)
            tp = _coconut.unmatched  #894 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, EnumKind):  #894 (line in Coconut source)
            _coconut_match_temp_169 = _coconut_match_data_fields(_coconut_case_match_to_8, EnumKind, 'EnumKind', 2)  #894 (line in Coconut source)
            if _coconut_match_temp_169 is not None:  #894 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_169[0]  #894 (line in Coconut source)
                _coconut_case_match_check_8 = True  #894 (line in Coconut source)
        if _coconut_case_match_check_8:  #894 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #894 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #894 (line in Coconut source)
            return [tp,]  #894 (line in Coconut source)
        if _coconut_case_match_check_8 is False:  #895 (line in Coconut source)
            if TYPE_CHECKING:  #895 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #895 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut.unmatched  #895 (line in Coconut source)
                tp = _coconut.unmatched  #895 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, MessageKind):  #895 (line in Coconut source)
                _coconut_match_temp_170 = _coconut_match_data_fields(_coconut_case_match_to_8, MessageKind, 'MessageKind', 1)  #895 (line in Coconut source)
                if _coconut_match_temp_170 is not None:  #895 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_170[0]  #895 (line in Coconut source)
                    _coconut_case_match_check_8 = True  #895 (line in Coconut source)
            if _coconut_case_match_check_8:  #895 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #895 (line in Coconut source)
            if _coconut_case_match_check_8 is True:  #895 (line in Coconut source)
                return [tp,]  #895 (line in Coconut source)
        return []  #896 (line in Coconut source)


else:  #886 (line in Coconut source)
    @_coconut_tco  #886 (line in Coconut source)
    @_coconut_match_params('0 shape', {"shape": 'Shape', "return": 'T.List[T.Any]'})  #886 (line in Coconut source)
    def _types_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #886 (line in Coconut source)

        while True:  #886 (line in Coconut source)
            _coconut_match_check_14 = False  # type: _coconut.bool  #886 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #886 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #886 (line in Coconut source)
            if not _coconut_match_check_14:  #888 (line in Coconut source)
                if _coconut_match_args_len == 1:  #888 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_match_args[0]  #888 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_171, Alternatives):  #888 (line in Coconut source)
                        _coconut_match_temp_172 = _coconut_match_temp_171 if _coconut_type(_coconut_match_temp_171) is Alternatives and _coconut.len(_coconut_match_temp_171) == 2 else _coconut_match_data_fields(_coconut_match_temp_171, Alternatives, 'Alternatives', 2)  #888 (line in Coconut source)
                        if _coconut_match_temp_172 is not None:  #888 (line in Coconut source)
                            _coconut_match_set_name_options = _coconut_match_temp_172[0]  #888 (line in Coconut source)
                            if not _coconut_match_kwargs:  #888 (line in Coconut source)
                                _coconut_match_check_14 = True  #888 (line in Coconut source)
                if _coconut_match_check_14:  #888 (line in Coconut source)
                    options = _coconut_match_set_name_options  #888 (line in Coconut source)

                    return [x for _, spec in options for x in _types_in(spec.shape)]  #889 (line in Coconut source)

            if not _coconut_match_check_14:  #891 (line in Coconut source)
                if _coconut_match_args_len == 1:  #891 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_args[0]  #891 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_173, Table):  #891 (line in Coconut source)
                        _coconut_match_temp_174 = _coconut_match_temp_173 if _coconut_type(_coconut_match_temp_173) is Table and _coconut.len(_coconut_match_temp_173) == 2 else _coconut_match_data_fields(_coconut_match_temp_173, Table, 'Table', 2)  #891 (line in Coconut source)
                        if _coconut_match_temp_174 is not None:  #891 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_174[1]  #891 (line in Coconut source)
                            if not _coconut_match_kwargs:  #891 (line in Coconut source)
                                _coconut_match_check_14 = True  #891 (line in Coconut source)
                if _coconut_match_check_14:  #891 (line in Coconut source)
                    value = _coconut_match_set_name_value  #891 (line in Coconut source)

                    try:  #891 (line in Coconut source)
                        _coconut_tre_check_0 = _types_in is _coconut_recursive_func_2  #891 (line in Coconut source)
                    except _coconut.NameError:  #891 (line in Coconut source)
                        _coconut_tre_check_0 = False  #891 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #891 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (One(value),), {}  #891 (line in Coconut source)
                        continue  #891 (line in Coconut source)
                    else:  #891 (line in Coconut source)
                        return _coconut_tail_call_of(_types_in)(One(value))  #891 (line in Coconut source)


            if not _coconut_match_check_14:  #892 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shape" in _coconut_match_kwargs)):  #892 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shape")  #892 (line in Coconut source)
                    _coconut_match_set_name_shape = _coconut_match_temp_175  #892 (line in Coconut source)
                    if not _coconut_match_kwargs:  #892 (line in Coconut source)
                        _coconut_match_check_14 = True  #892 (line in Coconut source)
                if _coconut_match_check_14:  #892 (line in Coconut source)
                    shape = _coconut_match_set_name_shape  #892 (line in Coconut source)

                    _coconut_case_match_to_8 = T.cast(T.Any, shape).kind  #893 (line in Coconut source)
                    _coconut_case_match_check_8 = False  # type: _coconut.bool  #894 (line in Coconut source)
                    if TYPE_CHECKING:  #894 (line in Coconut source)
                        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #894 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut.unmatched  #894 (line in Coconut source)
                        tp = _coconut.unmatched  #894 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_8, EnumKind):  #894 (line in Coconut source)
                        _coconut_match_temp_169 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is EnumKind and _coconut.len(_coconut_case_match_to_8) == 2 else _coconut_match_data_fields(_coconut_case_match_to_8, EnumKind, 'EnumKind', 2)  #894 (line in Coconut source)
                        if _coconut_match_temp_169 is not None:  #894 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_169[0]  #894 (line in Coconut source)
                            _coconut_case_match_check_8 = True  #894 (line in Coconut source)
                    if _coconut_case_match_check_8:  #894 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #894 (line in Coconut source)
                    if _coconut_case_match_check_8 is True:  #894 (line in Coconut source)
                        return [tp,]  #894 (line in Coconut source)
                    if _coconut_case_match_check_8 is False:  #895 (line in Coconut source)
                        if TYPE_CHECKING:  #895 (line in Coconut source)
                            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #895 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut.unmatched  #895 (line in Coconut source)
                            tp = _coconut.unmatched  #895 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_8, MessageKind):  #895 (line in Coconut source)
                            _coconut_match_temp_170 = _coconut_case_match_to_8 if _coconut_type(_coconut_case_match_to_8) is MessageKind and _coconut.len(_coconut_case_match_to_8) == 1 else _coconut_match_data_fields(_coconut_case_match_to_8, MessageKind, 'MessageKind', 1)  #895 (line in Coconut source)
                            if _coconut_match_temp_170 is not None:  #895 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_170[0]  #895 (line in Coconut source)
                                _coconut_case_match_check_8 = True  #895 (line in Coconut source)
                        if _coconut_case_match_check_8:  #895 (line in Coconut source)
                            tp = _coconut_match_set_name_tp  #895 (line in Coconut source)
                        if _coconut_case_match_check_8 is True:  #895 (line in Coconut source)
                            return [tp,]  #895 (line in Coconut source)
                    return []  #896 (line in Coconut source)



            if _coconut_match_check_14 is False:  #886 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _types_in', _coconut_match_args, _coconut_match_kwargs)  #886 (line in Coconut source)
            return None  #886 (line in Coconut source)

    _coconut_recursive_func_2 = _types_in  #886 (line in Coconut source)



__all__ = [  #899 (line in Coconut source)
    "Message",  #900 (line in Coconut source)
    "protoNamed",  #901 (line in Coconut source)
    "nameOf",  #902 (line in Coconut source)
    "enumerate_",  #903 (line in Coconut source)
    "def_",  #904 (line in Coconut source)
    "isDefault",  #905 (line in Coconut source)
    "toLazyByteString",  #906 (line in Coconut source)
    "fromByteString",  #907 (line in Coconut source)
    "fromB64",  #908 (line in Coconut source)
    "message",  #909 (line in Coconut source)
    "enum",  #910 (line in Coconut source)
    "definitions"]  #911 (line in Coconut source)
