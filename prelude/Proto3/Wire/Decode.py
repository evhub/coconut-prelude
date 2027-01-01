#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52f3e492

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Proto3/Wire/Decode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Wire.Decode (the proto3-wire package): messages from the bytes of Protocol
Buffers. It's meant to be imported qualified:

    import prelude.Proto3.Wire.Decode as Decode

    parser = liftA2(
        EchoResponse,
        Decode.one(Decode.text, "") `Decode.at` 1,
        Decode.one(Decode.uint64, 0) `Decode.at` 2,
    )
    Decode.parse(parser, bs)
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



import builtins as _builtins  #15 (line in Coconut source)
from struct import unpack as _unpack  #16 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.Data.Bifunctor import first  #20 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Proto3.Wire.Class import toProtoEnumMay  #22 (line in Coconut source)
from prelude.Proto3.Wire.Types import FieldNumber  #23 (line in Coconut source)


class _coconut_union_ParsedField(_coconut.union_base):  #26 (line in Coconut source)
    """
    data ParsedField
    -- a field's value, which says how many bytes it has, but not what they mean
    """  #30 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VarintField], _coconut.typing.Type[Fixed32Field], _coconut.typing.Type[Fixed64Field], _coconut.typing.Type[LengthDelimitedField]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ParsedField]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('VarintField', 'Fixed32Field', 'Fixed64Field', 'LengthDelimitedField')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ParsedField = _coconut.class_named(_coconut_py_str('ParsedField'))(_coconut_union_ParsedField)  #26 (line in Coconut source)
class VarintField(_coconut_union_ParsedField, _coconut.NamedTuple("VarintField", [("value", 'int')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('value',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        value: int  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #31 (line in Coconut source)
class Fixed32Field(_coconut_union_ParsedField, _coconut.NamedTuple("Fixed32Field", [("value", 'bytes')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('value',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        value: bytes  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #32 (line in Coconut source)
class Fixed64Field(_coconut_union_ParsedField, _coconut.NamedTuple("Fixed64Field", [("value", 'bytes')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('value',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        value: bytes  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #33 (line in Coconut source)
class LengthDelimitedField(_coconut_union_ParsedField, _coconut.NamedTuple("LengthDelimitedField", [("value", 'bytes')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('value',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        value: bytes  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #34 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    ParsedField: _coconut.typing.TypeAlias = VarintField | Fixed32Field | Fixed64Field | LengthDelimitedField  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_ParsedField.__union_variants__ = (VarintField, Fixed32Field, Fixed64Field, LengthDelimitedField)  #26 (line in Coconut source)
    _coconut_union_ParsedField.__union__ = _coconut_union_ParsedField  #26 (line in Coconut source)
    ParsedField = _coconut_union_ParsedField  #26 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    RawPrimitive = _coconut.TypeAliasType("RawPrimitive", 'ParsedField')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    RawPrimitive = _coconut_type_alias('RawPrimitive', 'ParsedField', _coconut.globals())  #37 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    RawField = _coconut.TypeAliasType("RawField", 'T.List[RawPrimitive]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    RawField = _coconut_type_alias('RawField', 'T.List[RawPrimitive]', _coconut.globals())  #38 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    RawMessage = _coconut.TypeAliasType("RawMessage", 'T.Mapping[int, RawField]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    RawMessage = _coconut_type_alias('RawMessage', 'T.Mapping[int, RawField]', _coconut.globals())  #39 (line in Coconut source)



# What can go wrong:


class ParseError(Exception):  #45 (line in Coconut source)
    """
    data ParseError
    """  #48 (line in Coconut source)

    def __eq__(self, other: object) -> _builtins.bool:  #50 (line in Coconut source)
        return type(self) is type(other) and self.args == T.cast(ParseError, other).args  #51 (line in Coconut source)


    def __hash__(self) -> int:  #53 (line in Coconut source)
        return hash((type(self), str(self)))  #53 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

class WireTypeError(ParseError):  #56 (line in Coconut source)
    """A field has another kind of value than it should."""  #57 (line in Coconut source)


class BinaryError(ParseError):  #60 (line in Coconut source)
    """The bytes don't make sense."""  #61 (line in Coconut source)


class EmbeddedError(ParseError):  #64 (line in Coconut source)
    """
    Something's wrong inside of an embedded message.
    """  #67 (line in Coconut source)
    def __str__(self) -> str:  #68 (line in Coconut source)
        return ": ".join([str(x) for x in self.args if x is not None])  #68 (line in Coconut source)


    # Reading bytes:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #68 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def get_varint(bs: bytes, pos: int) -> (_coconut.typing.Tuple[int, int]):  #74 (line in Coconut source)
    """A number at a position, and the position after it."""  #75 (line in Coconut source)
    return _coconut_tail_call_of(_groups)(bs, pos, 0, 0)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get_varint)  #74 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _groups(bs: bytes, pos: int, shift: int, before: int) -> (_coconut.typing.Tuple[int, int]):  #79 (line in Coconut source)
    while True:  #79 (line in Coconut source)
        if pos >= len(bs):  #80 (line in Coconut source)
            raise BinaryError("the bytes end inside of a number")  #81 (line in Coconut source)
        if shift > 63:  #82 (line in Coconut source)
            raise BinaryError("a number that's too long")  #83 (line in Coconut source)
        byte = bs[pos]  #84 (line in Coconut source)
        if byte < 128:  #85 (line in Coconut source)
            return (before | byte << shift) & 0xffffffffffffffff, pos + 1  #86 (line in Coconut source)
        try:  #87 (line in Coconut source)
            _coconut_tre_check_0 = _groups is _coconut_recursive_func_0  #87 (line in Coconut source)
        except _coconut.NameError:  #87 (line in Coconut source)
            _coconut_tre_check_0 = False  #87 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #87 (line in Coconut source)
            (bs, pos, shift, before,) = (bs, pos + 1, shift + 7, before | (byte & 127) << shift,)  #87 (line in Coconut source)
            continue  #87 (line in Coconut source)
        else:  #87 (line in Coconut source)
            return _coconut_tail_call_of(_groups)(bs, pos + 1, shift + 7, before | (byte & 127) << shift)  #87 (line in Coconut source)
        return None  #79 (line in Coconut source)


_coconut_recursive_func_0 = _groups  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #79 (line in Coconut source)


def zigZagDecode(n: int) -> int:  #90 (line in Coconut source)
    """
    zigZagDecode :: (Num a, Bits a) => a -> a
    """  #93 (line in Coconut source)
    return n >> 1 ^ -(n & 1)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zigZagDecode)  #90 (line in Coconut source)


def _fields_from(bs: bytes, pos: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, ParsedField]), int])]:  #97 (line in Coconut source)
    """The next field, and the position after it."""  #98 (line in Coconut source)
    if pos == len(bs):  #99 (line in Coconut source)
        return None  #100 (line in Coconut source)
    header, start = get_varint(bs, pos)  #101 (line in Coconut source)
    num = header >> 3  #102 (line in Coconut source)
    if num == 0:  #103 (line in Coconut source)
        raise BinaryError("a field has the number 0")  #104 (line in Coconut source)
    _coconut_case_match_to_0 = header & 7  #105 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #106 (line in Coconut source)
    if _coconut_case_match_to_0 == 0:  #106 (line in Coconut source)
        _coconut_case_match_check_0 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
        n, end = get_varint(bs, start)  #107 (line in Coconut source)
        return (num, VarintField(n)), end  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
        if _coconut_case_match_to_0 == 1:  #109 (line in Coconut source)
            _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            return (num, Fixed64Field(_exactly(bs, start, 8))), start + 8  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
        if _coconut_case_match_to_0 == 2:  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
            size, inside = get_varint(bs, start)  #112 (line in Coconut source)
            return (num, LengthDelimitedField(_exactly(bs, inside, size))), inside + size  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
        if _coconut_case_match_to_0 == 5:  #114 (line in Coconut source)
            _coconut_case_match_check_0 = True  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            return (num, Fixed32Field(_exactly(bs, start, 4))), start + 4  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        if TYPE_CHECKING:  #116 (line in Coconut source)
            kind = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #116 (line in Coconut source)
            assert _coconut_case_match_to_0 not in (0, 1, 2, 5)  #116 (line in Coconut source)
        kind = _coconut_case_match_to_0  #116 (line in Coconut source)
        raise BinaryError(f"there's no wire type {kind}")  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_from)  #97 (line in Coconut source)


def _exactly(bs: bytes, start: int, size: int) -> bytes:  #120 (line in Coconut source)
    if start + size > len(bs):  #121 (line in Coconut source)
        raise BinaryError("not enough bytes")  #122 (line in Coconut source)
    return bs[start:start + size]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #120 (line in Coconut source)


def wire_fields(bs: bytes) -> T.Iterator[(_coconut.typing.Tuple[int, ParsedField])]:  #126 (line in Coconut source)
    """A message's fields, in their order."""  #127 (line in Coconut source)
    return iter(unfold(_coconut_partial(_fields_from, bs), 0))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wire_fields)  #126 (line in Coconut source)


def raw_message(bs: bytes) -> RawMessage:  #131 (line in Coconut source)
    """All of the values of each field."""  #132 (line in Coconut source)
    return collectby(_coconut.operator.itemgetter((0)), wire_fields(bs), value_func=_coconut.operator.itemgetter((1)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw_message)  #131 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def _caught(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[ParseError, _coconut_typevar_A_0]:  #136 (line in Coconut source)
    try:  #137 (line in Coconut source)
        return Right(thunk())  #138 (line in Coconut source)
    except ParseError as problem:  #139 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problem)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def decodeWire(bs: bytes) -> Either[str, T.List[(_coconut.typing.Tuple[FieldNumber, ParsedField])]]:  #143 (line in Coconut source)
    """
    decodeWire :: ByteString -> Either String [(FieldNumber, ParsedField)]
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(first)(str, _caught(lambda: list(wire_fields(bs))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWire)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def decodeWireMessage(bs: bytes) -> Either[str, RawMessage]:  #150 (line in Coconut source)
    """
    decodeWireMessage :: ByteString -> Either String RawMessage
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(first)(str, _caught(lambda: raw_message(bs)))  #154 (line in Coconut source)


# Parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWireMessage)  #150 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #170 (line in Coconut source)
if TYPE_CHECKING:  #160 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_I_0], _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_A_1]):  #160 (line in Coconut source)
        __match_args__ = ('reads',)  #160 (line in Coconut source)
        def __new__(cls, reads: '_coconut.typing.Callable[[_coconut_typevar_I_0], _coconut_typevar_A_1]'):  #160 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #160 (line in Coconut source)
        @_coconut.property  #160 (line in Coconut source)
        def reads(self) -> '_coconut.typing.Callable[[_coconut_typevar_I_0], _coconut_typevar_A_1]':  #160 (line in Coconut source)
            raise _coconut.NotImplementedError()  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.NamedTuple("Parser", [("reads", '_coconut.typing.Callable[[_coconut_typevar_I_0], _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_A_1]):  #160 (line in Coconut source)
        __slots__ = ()  #160 (line in Coconut source)
class Parser(_coconut_data_fields_Parser[_coconut_typevar_I_0, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_A_1]):  #160 (line in Coconut source)
    """
    newtype Parser input a = Parser { runParser :: input -> Either ParseError a }
    -- here its function raises a ParseError instead
    """  #164 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('reads',)  #160 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        reads: _coconut.typing.Callable[[_coconut_typevar_I_0], _coconut_typevar_A_1]  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reads,) = _coconut.data_field_getters(1)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #160 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #160 (line in Coconut source)
        __iter_getitem__ = None  #160 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Parser[_coconut_typevar_I_0, _coconut_typevar_B_0]:  #165 (line in Coconut source)
        return Parser(_coconut_base_compose(self.reads, (func, 0, False)))  #165 (line in Coconut source)


    @staticmethod  #167 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Parser[T.Any, _coconut_typevar_B_1]:  #168 (line in Coconut source)
        return Parser(const(x))  #168 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Parser[_coconut_typevar_I_0, _coconut_typevar_B_2]]) -> Parser[_coconut_typevar_I_0, _coconut_typevar_B_2]:  #170 (line in Coconut source)
        return Parser(lambda given: func(self.reads(given)).reads(given))  #171 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reads',))  #171 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def runParser(parser: Parser[_coconut_typevar_I_1, _coconut_typevar_A_2], given: _coconut_typevar_I_1) -> Either[ParseError, _coconut_typevar_A_2]:  #174 (line in Coconut source)
    """
    runParser :: Parser input a -> input -> Either ParseError a
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_caught)(lambda: parser.reads(given))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #174 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def parse(parser: Parser[RawMessage, _coconut_typevar_A_3], bs: bytes) -> Either[ParseError, _coconut_typevar_A_3]:  #181 (line in Coconut source)
    """
    parse :: Parser RawMessage a -> ByteString -> Either ParseError a
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_caught)(lambda: parser.reads(raw_message(bs)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #181 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def foldFields(  #188 (line in Coconut source)
    parsers: T.Mapping[int, (_coconut.typing.Tuple[Parser[RawPrimitive, T.Any], _coconut.typing.Callable[[T.Any, _coconut_typevar_S_0], _coconut_typevar_S_0]])],  #189 (line in Coconut source)
    start: _coconut_typevar_S_0,  #190 (line in Coconut source)
    fields: _coconut.typing.Iterable[(_coconut.typing.Tuple[FieldNumber, ParsedField])]  #191 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_S_0]:  #192 (line in Coconut source)
    """
    foldFields :: IntMap (Parser RawPrimitive a, a -> acc -> acc) -> acc -> [(FieldNumber, ParsedField)] -> Either ParseError acc
    -- goes through a message's fields in their order, without those that it has no
    --  parser for
    """  #197 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _coconut_where_step_0(acc: _coconut_typevar_S_0, field: (_coconut.typing.Tuple[int, ParsedField])) -> _coconut_typevar_S_0:  #199 (line in Coconut source)
        if field[0] not in parsers:  #200 (line in Coconut source)
            return acc  #201 (line in Coconut source)
        parser, func = parsers[field[0]]  #202 (line in Coconut source)
        return _coconut_tail_call_of(func)(parser.reads(field[1]), acc)  #203 (line in Coconut source)


    # Values:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"_coconut_typevar_S_0": lambda: _coconut_typevar_S_0, "_coconut": lambda: _coconut, "int": lambda: int, "ParsedField": lambda: ParsedField})  #199 (line in Coconut source)


    return _coconut_tail_call_of(_caught)(lambda: reduce(_coconut_where_step_0, fields, start))  #198 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldFields)  #188 (line in Coconut source)


def wrong_type(expected: str, field: ParsedField) -> T.NoReturn:  #209 (line in Coconut source)
    raise WireTypeError(f"Wrong wiretype. Expected {expected} but got {field}")  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrong_type)  #209 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def from_varint(field: RawPrimitive) -> int:  #213 (line in Coconut source)

        if _coconut.isinstance(field, VarintField):  #215 (line in Coconut source)
            n = field.value  #215 (line in Coconut source)
            return n  #215 (line in Coconut source)
        return wrong_type("varint", field)  #216 (line in Coconut source)


else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('0 field', {"field": 'RawPrimitive', "return": 'int'})  #213 (line in Coconut source)
    def from_varint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, VarintField):  #215 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is VarintField and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, VarintField, 'VarintField', 1)  #215 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                n = _coconut_match_set_name_n  #215 (line in Coconut source)

                return n  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #216 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_2  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                field = _coconut_match_set_name_field  #216 (line in Coconut source)

                return _coconut_tail_call_of(wrong_type)("varint", field)  #216 (line in Coconut source)



        if _coconut_match_check_0 is False:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def from_varint', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)




if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def from_bytes(field: RawPrimitive) -> bytes:  #219 (line in Coconut source)

        if _coconut.isinstance(field, LengthDelimitedField):  #221 (line in Coconut source)
            bs = field.value  #221 (line in Coconut source)
            return bs  #221 (line in Coconut source)
        return wrong_type("bytes", field)  #222 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 field', {"field": 'RawPrimitive', "return": 'bytes'})  #219 (line in Coconut source)
    def from_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        if not _coconut_match_check_1:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, LengthDelimitedField):  #221 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is LengthDelimitedField and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, LengthDelimitedField, 'LengthDelimitedField', 1)  #221 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_4[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #221 (line in Coconut source)

                return bs  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #222 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_5  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                field = _coconut_match_set_name_field  #222 (line in Coconut source)

                return _coconut_tail_call_of(wrong_type)("bytes", field)  #222 (line in Coconut source)



        if _coconut_match_check_1 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def from_bytes', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




@_coconut_tco  #225 (line in Coconut source)
def from_fixed32(layout: str, field: RawPrimitive) -> T.Any:  #225 (line in Coconut source)
    if (_coconut.isinstance)(field, Fixed32Field):  #226 (line in Coconut source)
        return _unpack(layout, field.value)[0]  #226 (line in Coconut source)
    return _coconut_tail_call_of(wrong_type)("fixed32", field)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_fixed32)  #225 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def from_fixed64(layout: str, field: RawPrimitive) -> T.Any:  #231 (line in Coconut source)
    if (_coconut.isinstance)(field, Fixed64Field):  #232 (line in Coconut source)
        return _unpack(layout, field.value)[0]  #232 (line in Coconut source)
    return _coconut_tail_call_of(wrong_type)("fixed64", field)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_fixed64)  #231 (line in Coconut source)


def as_text(bs: bytes) -> str:  #237 (line in Coconut source)
    try:  #238 (line in Coconut source)
        return bs.decode("utf-8")  #239 (line in Coconut source)
    except UnicodeDecodeError as problem:  #240 (line in Coconut source)
        raise BinaryError(f"Failed to decode UTF-8: {problem}") from None  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_text)  #237 (line in Coconut source)


def as_signed(bits: int, n: int) -> int:  #244 (line in Coconut source)
    """The lowest bits of a number, of which the first is the sign."""  #245 (line in Coconut source)
    _coconut_where_half_0 = 1 << (bits - 1)  #247 (line in Coconut source)


    return (n + _coconut_where_half_0) % (2 * _coconut_where_half_0) - _coconut_where_half_0  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_signed)  #244 (line in Coconut source)


def as_unsigned(bits: int, n: int) -> int:  #250 (line in Coconut source)
    return n % (1 << bits)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(as_unsigned)  #250 (line in Coconut source)


int32: Parser[RawPrimitive, int] = Parser(_coconut_base_compose(from_varint, (_coconut_partial(as_signed, 32), 0, False)))  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)
int64: Parser[RawPrimitive, int] = Parser(_coconut_base_compose(from_varint, (_coconut_partial(as_signed, 64), 0, False)))  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #254 (line in Coconut source)
uint32: Parser[RawPrimitive, int] = Parser(_coconut_base_compose(from_varint, (_coconut_partial(as_unsigned, 32), 0, False)))  #255 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #255 (line in Coconut source)
uint64: Parser[RawPrimitive, int] = Parser(from_varint)  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)
sint32: Parser[RawPrimitive, int] = Parser(  #257 (line in Coconut source)
    _coconut_base_compose(from_varint, (_coconut_partial(as_unsigned, 32), 0, False), (zigZagDecode, 0, False)))  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #257 (line in Coconut source)
sint64: Parser[RawPrimitive, int] = Parser(_coconut_base_compose(from_varint, (zigZagDecode, 0, False)))  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)
fixed32: Parser[RawPrimitive, int] = Parser(_coconut_partial(from_fixed32, "<I"))  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)
fixed64: Parser[RawPrimitive, int] = Parser(_coconut_partial(from_fixed64, "<Q"))  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)
sfixed32: Parser[RawPrimitive, int] = Parser(_coconut_partial(from_fixed32, "<i"))  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)
sfixed64: Parser[RawPrimitive, int] = Parser(_coconut_partial(from_fixed64, "<q"))  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)
float: Parser[RawPrimitive, T.Any] = Parser(_coconut_partial(from_fixed32, "<f"))  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)
double: Parser[RawPrimitive, T.Any] = Parser(_coconut_partial(from_fixed64, "<d"))  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)
bool: Parser[RawPrimitive, T.Any] = Parser(_coconut_base_compose(from_varint, ((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ())), 0, False)))  #267 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #267 (line in Coconut source)
byteString: Parser[RawPrimitive, T.Any] = Parser(from_bytes)  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)
text: Parser[RawPrimitive, str] = Parser(_coconut_base_compose(from_bytes, (as_text, 0, False)))  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def enum(tp: T.Any) -> Parser[RawPrimitive, Either[int, T.Any]]:  #272 (line in Coconut source)
    """
    enum :: ProtoEnum e => Parser RawPrimitive (Either Int32 e)
    -- of a type, or a number that it doesn't have
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(int32.__fmap__)(lambda n: maybe_right(n, toProtoEnumMay(tp, n)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #272 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #280 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def maybe_right(x: _coconut_typevar_A_4, found: Maybe[_coconut_typevar_B_3]) -> Either[_coconut_typevar_A_4, _coconut_typevar_B_3]:  #280 (line in Coconut source)
    _coconut_case_match_to_1 = found  #281 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #282 (line in Coconut source)
        _coconut_match_set_name_y = _coconut.unmatched  #282 (line in Coconut source)
        y = _coconut.unmatched  #282 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #282 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #282 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_6[0]  #282 (line in Coconut source)
            _coconut_case_match_check_1 = True  #282 (line in Coconut source)
    if _coconut_case_match_check_1:  #282 (line in Coconut source)
        y = _coconut_match_set_name_y  #282 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #282 (line in Coconut source)
        return _coconut_tail_call_of(Right)(y)  #282 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #283 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #283 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #283 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #283 (line in Coconut source)
                _coconut_case_match_check_1 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #283 (line in Coconut source)
            return _coconut_tail_call_of(Left)(x)  #283 (line in Coconut source)


    # Many in one field:


    if _coconut_case_match_check_1 is False:  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #281 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #281 (line in Coconut source)
                _coconut.match_already_handled()  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #281 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #281 (line in Coconut source)

    raise _coconut_MatchError('match found:', _coconut_case_match_to_1)  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_right)  #280 (line in Coconut source)


def unpacked_varints(bs: bytes) -> T.List[int]:  #289 (line in Coconut source)
    return list(unfold(lambda pos: None if pos == len(bs) else get_varint(bs, pos), 0))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpacked_varints)  #289 (line in Coconut source)


def unpacked_fixed(size: int, kind: str, bs: bytes) -> T.List[T.Any]:  #293 (line in Coconut source)
    if len(bs) % size:  #294 (line in Coconut source)
        raise BinaryError("a packed field with a part of a number")  #295 (line in Coconut source)
    return list(_unpack(f"<{len(bs) // size}{kind}", bs))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpacked_fixed)  #293 (line in Coconut source)


packedVarints: Parser[RawPrimitive, T.List[int]] = Parser(  #299 (line in Coconut source)
    _coconut_base_compose(from_bytes, (unpacked_varints, 0, False)))  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)
packedFixed32: Parser[RawPrimitive, T.List[int]] = Parser(  #302 (line in Coconut source)
    _coconut_base_compose(from_bytes, (_coconut_partial(unpacked_fixed, 4, "I"), 0, False)))  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)
packedFixed64: Parser[RawPrimitive, T.List[int]] = Parser(  #305 (line in Coconut source)
    _coconut_base_compose(from_bytes, (_coconut_partial(unpacked_fixed, 8, "Q"), 0, False)))  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #305 (line in Coconut source)
packedFloats: Parser[RawPrimitive, T.List[T.Any]] = Parser(  #308 (line in Coconut source)
    _coconut_base_compose(from_bytes, (_coconut_partial(unpacked_fixed, 4, "f"), 0, False)))  #309 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)
packedDoubles: Parser[RawPrimitive, T.List[T.Any]] = Parser(  #311 (line in Coconut source)
    _coconut_base_compose(from_bytes, (_coconut_partial(unpacked_fixed, 8, "d"), 0, False)))  #312 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #311 (line in Coconut source)


# Fields:


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #319 (line in Coconut source)

def at(parser: Parser[RawField, _coconut_typevar_A_5], num: FieldNumber) -> Parser[RawMessage, _coconut_typevar_A_5]:  #319 (line in Coconut source)
    """
    at :: Parser RawField a -> FieldNumber -> Parser RawMessage a
    """  #322 (line in Coconut source)
    return Parser(lambda message: parser.reads(message.get(num, [])))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #319 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #326 (line in Coconut source)

def one(parser: Parser[RawPrimitive, _coconut_typevar_A_6], default: _coconut_typevar_A_6) -> Parser[RawField, _coconut_typevar_A_6]:  #326 (line in Coconut source)
    """
    one :: Parser RawPrimitive a -> a -> Parser RawField a
    -- the last of a field's values, or a default
    """  #330 (line in Coconut source)
    return Parser(lambda field: parser.reads(field[-1]) if field else default)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one)  #326 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #334 (line in Coconut source)

def optional(parser: Parser[RawPrimitive, _coconut_typevar_A_7]) -> Parser[RawField, Maybe[_coconut_typevar_A_7]]:  #334 (line in Coconut source)
    """
    optional :: Parser RawPrimitive a -> Parser RawField (Maybe a)
    """  #337 (line in Coconut source)
    return Parser(lambda field: Just(parser.reads(field[-1])) if field else nothing)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #334 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #341 (line in Coconut source)

def repeated(parser: Parser[RawPrimitive, _coconut_typevar_A_8]) -> Parser[RawField, T.List[_coconut_typevar_A_8]]:  #341 (line in Coconut source)
    """
    repeated :: Parser RawPrimitive a -> Parser RawField [a]
    """  #344 (line in Coconut source)
    return Parser(lambda field: [parser.reads(x) for x in field])  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeated)  #341 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #348 (line in Coconut source)

def embedded(parser: Parser[RawMessage, _coconut_typevar_A_9]) -> Parser[RawField, Maybe[_coconut_typevar_A_9]]:  #348 (line in Coconut source)
    """
    embedded :: Parser RawMessage a -> Parser RawField (Maybe a)
    -- a message in a field. If the field is there more than once, all of them
    --  together are the message
    """  #353 (line in Coconut source)
    return Parser(lambda field: (  #354 (line in Coconut source)
        Just(_embedded(parser.reads, b"".join(map(from_bytes, field))))  #355 (line in Coconut source)
        if field  #356 (line in Coconut source)
        else nothing))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedded)  #348 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #361 (line in Coconut source)

def embedded_(parser: Parser[RawMessage, _coconut_typevar_A_10]) -> Parser[RawPrimitive, _coconut_typevar_A_10]:  #361 (line in Coconut source)
    """
    embedded' :: Parser RawMessage a -> Parser RawPrimitive a
    -- for a field of many messages: repeated(embedded_(parser))
    """  #365 (line in Coconut source)
    return Parser(_coconut_base_compose(from_bytes, (_coconut_partial(_embedded, parser.reads), 0, False)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedded_)  #361 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #369 (line in Coconut source)

def _embedded(reads: _coconut.typing.Callable[[RawMessage], _coconut_typevar_A_11], bs: bytes) -> _coconut_typevar_A_11:  #369 (line in Coconut source)
    try:  #370 (line in Coconut source)
        return reads(raw_message(bs))  #371 (line in Coconut source)
    except ParseError as problem:  #372 (line in Coconut source)
        raise EmbeddedError("Failed to parse embedded message", problem) from problem  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_embedded)  #369 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #376 (line in Coconut source)

def oneof(  #376 (line in Coconut source)
    default: _coconut_typevar_A_12,  #377 (line in Coconut source)
    parsers: _coconut.typing.Sequence[(_coconut.typing.Tuple[FieldNumber, Parser[RawField, _coconut_typevar_A_12]])]  #378 (line in Coconut source)
    ) -> Parser[RawMessage, _coconut_typevar_A_12]:  #379 (line in Coconut source)
    """
    oneof :: a -> [(FieldNumber, Parser RawField a)] -> Parser RawMessage a
    -- the first of some fields that's there
    """  #383 (line in Coconut source)
    return Parser(lambda message: (  #384 (line in Coconut source)
        [parser.reads(message[num]) for num, parser in parsers if num in message][:1]  #385 (line in Coconut source)
        or [default,]  #386 (line in Coconut source)
        )[0])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #376 (line in Coconut source)


__all__ = [  #390 (line in Coconut source)
    "ParsedField",  #391 (line in Coconut source)
    "VarintField",  #392 (line in Coconut source)
    "Fixed32Field",  #393 (line in Coconut source)
    "Fixed64Field",  #394 (line in Coconut source)
    "LengthDelimitedField",  #395 (line in Coconut source)
    "RawPrimitive",  #396 (line in Coconut source)
    "RawField",  #397 (line in Coconut source)
    "RawMessage",  #398 (line in Coconut source)
    "ParseError",  #399 (line in Coconut source)
    "WireTypeError",  #400 (line in Coconut source)
    "BinaryError",  #401 (line in Coconut source)
    "EmbeddedError",  #402 (line in Coconut source)
    "get_varint",  #403 (line in Coconut source)
    "zigZagDecode",  #404 (line in Coconut source)
    "wire_fields",  #405 (line in Coconut source)
    "raw_message",  #406 (line in Coconut source)
    "decodeWire",  #407 (line in Coconut source)
    "decodeWireMessage",  #408 (line in Coconut source)
    "Parser",  #409 (line in Coconut source)
    "runParser",  #410 (line in Coconut source)
    "parse",  #411 (line in Coconut source)
    "foldFields",  #412 (line in Coconut source)
    "wrong_type",  #413 (line in Coconut source)
    "from_varint",  #414 (line in Coconut source)
    "from_bytes",  #415 (line in Coconut source)
    "from_fixed32",  #416 (line in Coconut source)
    "from_fixed64",  #417 (line in Coconut source)
    "as_text",  #418 (line in Coconut source)
    "as_signed",  #419 (line in Coconut source)
    "as_unsigned",  #420 (line in Coconut source)
    "int32",  #421 (line in Coconut source)
    "int64",  #422 (line in Coconut source)
    "uint32",  #423 (line in Coconut source)
    "uint64",  #424 (line in Coconut source)
    "sint32",  #425 (line in Coconut source)
    "sint64",  #426 (line in Coconut source)
    "fixed32",  #427 (line in Coconut source)
    "fixed64",  #428 (line in Coconut source)
    "sfixed32",  #429 (line in Coconut source)
    "sfixed64",  #430 (line in Coconut source)
    "double",  #431 (line in Coconut source)
    "byteString",  #432 (line in Coconut source)
    "text",  #433 (line in Coconut source)
    "enum",  #434 (line in Coconut source)
    "maybe_right",  #435 (line in Coconut source)
    "unpacked_varints",  #436 (line in Coconut source)
    "unpacked_fixed",  #437 (line in Coconut source)
    "packedVarints",  #438 (line in Coconut source)
    "packedFixed32",  #439 (line in Coconut source)
    "packedFixed64",  #440 (line in Coconut source)
    "packedFloats",  #441 (line in Coconut source)
    "packedDoubles",  #442 (line in Coconut source)
    "at",  #443 (line in Coconut source)
    "one",  #444 (line in Coconut source)
    "optional",  #445 (line in Coconut source)
    "repeated",  #446 (line in Coconut source)
    "embedded",  #447 (line in Coconut source)
    "embedded_",  #448 (line in Coconut source)
    "oneof"]  #449 (line in Coconut source)
