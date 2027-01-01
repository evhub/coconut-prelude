#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x77dcf106

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Proto3/Suite/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Suite.Types (the proto3-suite package): the types of fields that Python has no
type of its own for. Each of them is an int, a float, or the like, with the name that
it has in a .proto file:

    data Measurement(sensor: uint32, offset: sint64, value: float32)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import builtins as _builtins  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

import prelude.Proto3.Suite.DotProto.AST as _AST  #12 (line in Coconut source)
from prelude.Proto3.Wire.Types import FieldNumber  #13 (line in Coconut source)


class ProtoField(_coconut.NamedTuple("ProtoField", [("number", '_coconut.typing.Optional[FieldNumber]'), ("name", '_coconut.typing.Optional[str]'), ("jsonName", '_coconut.typing.Optional[str]'), ("packed", '_coconut.typing.Optional[_builtins.bool]'), ("comment", 'str')])):  #16 (line in Coconut source)
    """
    What a .proto file says of a field, if it's not what its type and its position say:

        data Person(
            fullName: T.Annotated[str, ProtoField(3, name="full_name")],
            scores: T.Annotated[sint32[], ProtoField(packed=False)],
        )

    A field without a number has the one after the field before it.
    """  #32 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('number', 'name', 'jsonName', 'packed', 'comment')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        number: _coconut.typing.Optional[FieldNumber]  #16 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #16 (line in Coconut source)
        jsonName: _coconut.typing.Optional[str]  #16 (line in Coconut source)
        packed: _coconut.typing.Optional[_builtins.bool]  #16 (line in Coconut source)
        comment: str  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name, jsonName, packed, comment,) = _coconut.data_field_getters(5)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        number: _coconut.typing.Optional[FieldNumber]=None,  #17 (line in Coconut source)
        name: _coconut.typing.Optional[str]=None,  #18 (line in Coconut source)
        jsonName: _coconut.typing.Optional[str]=None,  #19 (line in Coconut source)
        packed: _coconut.typing.Optional[_builtins.bool]=None,  #20 (line in Coconut source)
        comment: str=""):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (number, name, jsonName, packed, comment))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #16 (line in Coconut source)
        _field_defaults = {"number": __new__.__defaults__[0], "name": __new__.__defaults__[1], "jsonName": __new__.__defaults__[2], "packed": __new__.__defaults__[3], "comment": __new__.__defaults__[4]}  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name', 'jsonName', 'packed', 'comment'))  #16 (line in Coconut source)

class Wrapper(_coconut.collections.namedtuple("Wrapper", ())):  #35 (line in Coconut source)
    """For a value in a message of its own, as google.protobuf.StringValue."""  #36 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    int32 = _coconut.TypeAliasType("int32", 'T.Annotated[int, _AST.Int32()]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    int32 = _coconut_type_alias('int32', 'T.Annotated[int, _AST.Int32()]', _coconut.globals())  #39 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    int64 = _coconut.TypeAliasType("int64", 'T.Annotated[int, _AST.Int64()]')  # type: _coconut.typing.TypeAlias  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    int64 = _coconut_type_alias('int64', 'T.Annotated[int, _AST.Int64()]', _coconut.globals())  #40 (line in Coconut source)

if TYPE_CHECKING:  #41 (line in Coconut source)
    uint32 = _coconut.TypeAliasType("uint32", 'T.Annotated[int, _AST.UInt32()]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    uint32 = _coconut_type_alias('uint32', 'T.Annotated[int, _AST.UInt32()]', _coconut.globals())  #41 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    uint64 = _coconut.TypeAliasType("uint64", 'T.Annotated[int, _AST.UInt64()]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    uint64 = _coconut_type_alias('uint64', 'T.Annotated[int, _AST.UInt64()]', _coconut.globals())  #42 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    sint32 = _coconut.TypeAliasType("sint32", 'T.Annotated[int, _AST.SInt32()]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    sint32 = _coconut_type_alias('sint32', 'T.Annotated[int, _AST.SInt32()]', _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    sint64 = _coconut.TypeAliasType("sint64", 'T.Annotated[int, _AST.SInt64()]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    sint64 = _coconut_type_alias('sint64', 'T.Annotated[int, _AST.SInt64()]', _coconut.globals())  #44 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    fixed32 = _coconut.TypeAliasType("fixed32", 'T.Annotated[int, _AST.Fixed32()]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    fixed32 = _coconut_type_alias('fixed32', 'T.Annotated[int, _AST.Fixed32()]', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    fixed64 = _coconut.TypeAliasType("fixed64", 'T.Annotated[int, _AST.Fixed64()]')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    fixed64 = _coconut_type_alias('fixed64', 'T.Annotated[int, _AST.Fixed64()]', _coconut.globals())  #46 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    sfixed32 = _coconut.TypeAliasType("sfixed32", 'T.Annotated[int, _AST.SFixed32()]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    sfixed32 = _coconut_type_alias('sfixed32', 'T.Annotated[int, _AST.SFixed32()]', _coconut.globals())  #47 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    sfixed64 = _coconut.TypeAliasType("sfixed64", 'T.Annotated[int, _AST.SFixed64()]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    sfixed64 = _coconut_type_alias('sfixed64', 'T.Annotated[int, _AST.SFixed64()]', _coconut.globals())  #48 (line in Coconut source)

# (.proto files call these two float and double)
if TYPE_CHECKING:  #50 (line in Coconut source)
    float32 = _coconut.TypeAliasType("float32", 'T.Annotated[float, _AST.Float()]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    float32 = _coconut_type_alias('float32', 'T.Annotated[float, _AST.Float()]', _coconut.globals())  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    double = _coconut.TypeAliasType("double", 'float')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    double = _coconut_type_alias('double', 'float', _coconut.globals())  #51 (line in Coconut source)


# An enum, or a number that it doesn't have (yet):
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    Enumerated = _coconut.TypeAliasType("Enumerated", '_coconut.typing.Union[_coconut_typevar_E_0, int]', type_params=(_coconut_typevar_E_0,))  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    Enumerated = _coconut_type_alias('Enumerated', '_coconut.typing.Union[_coconut_typevar_E_0, int]', _coconut.globals(), None, None, (_coconut_typevar_E_0,))  #54 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    DoubleValue = _coconut.TypeAliasType("DoubleValue", 'T.Annotated[_coconut.typing.Optional[float], Wrapper()]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    DoubleValue = _coconut_type_alias('DoubleValue', 'T.Annotated[_coconut.typing.Optional[float], Wrapper()]', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    FloatValue = _coconut.TypeAliasType("FloatValue", 'T.Annotated[_coconut.typing.Optional[float], Wrapper(), _AST.Float()]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    FloatValue = _coconut_type_alias('FloatValue', 'T.Annotated[_coconut.typing.Optional[float], Wrapper(), _AST.Float()]', _coconut.globals())  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    Int64Value = _coconut.TypeAliasType("Int64Value", 'T.Annotated[_coconut.typing.Optional[int], Wrapper()]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    Int64Value = _coconut_type_alias('Int64Value', 'T.Annotated[_coconut.typing.Optional[int], Wrapper()]', _coconut.globals())  #58 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    UInt64Value = _coconut.TypeAliasType("UInt64Value", 'T.Annotated[_coconut.typing.Optional[int], Wrapper(), _AST.UInt64()]')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    UInt64Value = _coconut_type_alias('UInt64Value', 'T.Annotated[_coconut.typing.Optional[int], Wrapper(), _AST.UInt64()]', _coconut.globals())  #59 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    Int32Value = _coconut.TypeAliasType("Int32Value", 'T.Annotated[_coconut.typing.Optional[int], Wrapper(), _AST.Int32()]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    Int32Value = _coconut_type_alias('Int32Value', 'T.Annotated[_coconut.typing.Optional[int], Wrapper(), _AST.Int32()]', _coconut.globals())  #60 (line in Coconut source)

if TYPE_CHECKING:  #61 (line in Coconut source)
    UInt32Value = _coconut.TypeAliasType("UInt32Value", 'T.Annotated[_coconut.typing.Optional[int], Wrapper(), _AST.UInt32()]')  # type: _coconut.typing.TypeAlias  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    UInt32Value = _coconut_type_alias('UInt32Value', 'T.Annotated[_coconut.typing.Optional[int], Wrapper(), _AST.UInt32()]', _coconut.globals())  #61 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    BoolValue = _coconut.TypeAliasType("BoolValue", 'T.Annotated[_coconut.typing.Optional[_builtins.bool], Wrapper()]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    BoolValue = _coconut_type_alias('BoolValue', 'T.Annotated[_coconut.typing.Optional[_builtins.bool], Wrapper()]', _coconut.globals())  #62 (line in Coconut source)

if TYPE_CHECKING:  #63 (line in Coconut source)
    StringValue = _coconut.TypeAliasType("StringValue", 'T.Annotated[_coconut.typing.Optional[str], Wrapper()]')  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    StringValue = _coconut_type_alias('StringValue', 'T.Annotated[_coconut.typing.Optional[str], Wrapper()]', _coconut.globals())  #63 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    BytesValue = _coconut.TypeAliasType("BytesValue", 'T.Annotated[_coconut.typing.Optional[_builtins.bytes], Wrapper()]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    BytesValue = _coconut_type_alias('BytesValue', 'T.Annotated[_coconut.typing.Optional[_builtins.bytes], Wrapper()]', _coconut.globals())  #64 (line in Coconut source)



class Any(_coconut.NamedTuple("Any", [("type_url", 'str'), ("value", '_builtins.bytes')])):  #67 (line in Coconut source)
    """google.protobuf.Any: a message with the name of its type."""  #68 (line in Coconut source)


    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('type_url', 'value')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        type_url: str  #67 (line in Coconut source)
        value: _builtins.bytes  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (type_url, value,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls, type_url: str="", value: _builtins.bytes=b""):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (type_url, value))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #67 (line in Coconut source)
        _field_defaults = {"type_url": __new__.__defaults__[0], "value": __new__.__defaults__[1]}  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('type_url', 'value'))  #67 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ())):  #71 (line in Coconut source)
    """google.protobuf.Empty"""  #72 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

__all__ = [  #75 (line in Coconut source)
    "ProtoField",  #76 (line in Coconut source)
    "Wrapper",  #77 (line in Coconut source)
    "int32",  #78 (line in Coconut source)
    "int64",  #79 (line in Coconut source)
    "uint32",  #80 (line in Coconut source)
    "uint64",  #81 (line in Coconut source)
    "sint32",  #82 (line in Coconut source)
    "sint64",  #83 (line in Coconut source)
    "fixed32",  #84 (line in Coconut source)
    "fixed64",  #85 (line in Coconut source)
    "sfixed32",  #86 (line in Coconut source)
    "sfixed64",  #87 (line in Coconut source)
    "float32",  #88 (line in Coconut source)
    "double",  #89 (line in Coconut source)
    "Enumerated",  #90 (line in Coconut source)
    "DoubleValue",  #91 (line in Coconut source)
    "FloatValue",  #92 (line in Coconut source)
    "Int64Value",  #93 (line in Coconut source)
    "UInt64Value",  #94 (line in Coconut source)
    "Int32Value",  #95 (line in Coconut source)
    "UInt32Value",  #96 (line in Coconut source)
    "BoolValue",  #97 (line in Coconut source)
    "StringValue",  #98 (line in Coconut source)
    "BytesValue",  #99 (line in Coconut source)
    "Any",  #100 (line in Coconut source)
    "Empty"]  #101 (line in Coconut source)
