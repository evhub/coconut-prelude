#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x50fd9b8e

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Proto3/Suite/DotProto/Rendering.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Suite.DotProto.Rendering (the proto3-suite package): .proto files as text.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Proto3.Suite.DotProto.AST import Aggregate  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import BoolLit  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProto  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoDefinition  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnum  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumField  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumOption  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumPart  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumReserved  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoField  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoIdentifier  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoImport  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessage  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageDefinition  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageField  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOneOf  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOption  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessagePart  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageReserved  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoOption  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoPrimType  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoReservedField  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoService  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServiceOption  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServicePart  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServiceRPCMethod  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoType  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoValue  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import FieldRange  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import FloatLit  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Identifier  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import IntLit  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Map  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Named  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Optional  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Prim  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import RPCMethod  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Repeated  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import ReservedIdentifier  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SingleField  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import StringLit  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Single  #7 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import identifierText  #7 (line in Coconut source)
from prelude.Proto3.Wire.Types import FieldNumber  #52 (line in Coconut source)


class RenderingOptions(_coconut.NamedTuple("RenderingOptions", [("roSelectorName", '_coconut.typing.Callable[[DotProtoIdentifier, DotProtoIdentifier, FieldNumber], str]'), ("roEnumMemberName", '_coconut.typing.Callable[[DotProtoIdentifier, DotProtoIdentifier], str]')])):  #55 (line in Coconut source)
    """
    data RenderingOptions
    -- what fields and the members of enums are called, from the name that they're in
    """  #66 (line in Coconut source)


    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('roSelectorName', 'roEnumMemberName')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        roSelectorName: _coconut.typing.Callable[[DotProtoIdentifier, DotProtoIdentifier, FieldNumber], str]  #55 (line in Coconut source)
        roEnumMemberName: _coconut.typing.Callable[[DotProtoIdentifier, DotProtoIdentifier], str]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (roSelectorName, roEnumMemberName,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    def __new__(cls,  #55 (line in Coconut source)
        roSelectorName: _coconut.typing.Callable[[DotProtoIdentifier, DotProtoIdentifier, FieldNumber], str]=  #56 (line in Coconut source)
            (lambda _message, field, _n: identifierText(field)),  #57 (line in Coconut source)
        roEnumMemberName: _coconut.typing.Callable[[DotProtoIdentifier, DotProtoIdentifier], str]=  #59 (line in Coconut source)
            (lambda _enum, member: identifierText(member))):  #60 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (roSelectorName, roEnumMemberName))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #55 (line in Coconut source)
        _field_defaults = {"roSelectorName": __new__.__defaults__[0], "roEnumMemberName": __new__.__defaults__[1]}  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('roSelectorName', 'roEnumMemberName'))  #55 (line in Coconut source)

defRenderingOptions: RenderingOptions = RenderingOptions()  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


def toProtoFile(options: RenderingOptions, proto: DotProto) -> str:  #72 (line in Coconut source)
    """
    toProtoFile :: RenderingOptions -> DotProto -> String
    """  #75 (line in Coconut source)
    return "\n".join([  #76 (line in Coconut source)
        'syntax = "proto3";',  #77 (line in Coconut source)
        *([] if proto.protoPackage is None else [  #78 (line in Coconut source)
            f"package {identifierText(proto.protoPackage)};",]),  #79 (line in Coconut source)
        *map(_import, proto.protoImports),  #81 (line in Coconut source)
        *map(_option, proto.protoOptions),  #82 (line in Coconut source)
        *flatten(map(_coconut_partial(_definition, options), proto.protoDefinitions))  #83 (line in Coconut source)
        ]) + "\n"  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toProtoFile)  #72 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def toProtoFileDef(proto: DotProto) -> str:  #87 (line in Coconut source)
    """
    toProtoFileDef :: DotProto -> String
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(toProtoFile)(defRenderingOptions, proto)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toProtoFileDef)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def packageFromDefs(package: str, definitions: _coconut.typing.Iterable[DotProtoDefinition]) -> DotProto:  #94 (line in Coconut source)
    """
    packageFromDefs :: String -> [DotProtoDefinition] -> DotProto
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(DotProto)(protoPackage=Single(package), protoDefinitions=tuple(definitions))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packageFromDefs)  #94 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def renderType(tp: _coconut.typing.Union[DotProtoType, DotProtoPrimType]) -> str:  #101 (line in Coconut source)
        """A type as it's written."""  #101 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Named, 'Named', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Repeated, 'Repeated', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Map, 'Map', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut.isinstance(tp, Named):  #104 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Named)(tp))[0]  #104 (line in Coconut source)
            return identifierText(name)  #104 (line in Coconut source)
        if _coconut.isinstance(tp, Prim):  #105 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_sentinel  #105 (line in Coconut source)
            return renderType(_coconut_case_tp_0)  #105 (line in Coconut source)
        if _coconut.isinstance(tp, Optional):  #106 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #106 (line in Coconut source)
            return f"optional {renderType(_coconut_case_tp_1)}"  #106 (line in Coconut source)
        if _coconut.isinstance(tp, Repeated):  #107 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #107 (line in Coconut source)
            return f"repeated {renderType(_coconut_case_tp_2)}"  #107 (line in Coconut source)
        if _coconut.isinstance(tp, Map):  #108 (line in Coconut source)
            key = value = _coconut_sentinel  #108 (line in Coconut source)
            return f"map<{renderType(key)}, {renderType(value)}>"  #108 (line in Coconut source)
        return type(tp).__name__.lower()  #109 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": '_coconut.typing.Union[DotProtoType, DotProtoPrimType]', "return": 'str'})  #101 (line in Coconut source)
    def renderType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """A type as it's written."""  #101 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #101 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #101 (line in Coconut source)
        while True:  #101 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #101 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
            if not _coconut_match_check_0:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Named if TYPE_CHECKING or _coconut_type(Named) is _coconut_type else _coconut_checkable(Named)):  #104 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Named, 'Named', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #104 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #104 (line in Coconut source)
                            _coconut_match_check_0 = None  #104 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Named, 'Named', 1, ())  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    name = _coconut_match_set_name_name  #104 (line in Coconut source)

                    return _coconut_tail_call_of(identifierText)(name)  #104 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Prim if TYPE_CHECKING or _coconut_type(Prim) is _coconut_type else _coconut_checkable(Prim)):  #105 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_3[0]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_0 = True  #105 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #105 (line in Coconut source)
                            _coconut_match_check_0 = None  #105 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Prim, 'Prim', 1, ())  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #105 (line in Coconut source)

                    try:  #105 (line in Coconut source)
                        _coconut_tre_check_0 = renderType is _coconut_recursive_func_0  #105 (line in Coconut source)
                    except _coconut.NameError:  #105 (line in Coconut source)
                        _coconut_tre_check_0 = False  #105 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(tp)  #105 (line in Coconut source)
                        continue  #105 (line in Coconut source)
                    else:  #105 (line in Coconut source)
                        return _coconut_tail_call_of(renderType)(tp)  #105 (line in Coconut source)


            if not _coconut_match_check_0:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Optional if TYPE_CHECKING or _coconut_type(Optional) is _coconut_type else _coconut_checkable(Optional)):  #106 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_5[0]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_0 = True  #106 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #106 (line in Coconut source)
                            _coconut_match_check_0 = None  #106 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Optional, 'Optional', 1, ())  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #106 (line in Coconut source)

                    return f"optional {renderType(tp)}"  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Repeated if TYPE_CHECKING or _coconut_type(Repeated) is _coconut_type else _coconut_checkable(Repeated)):  #107 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Repeated, 'Repeated', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_7[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #107 (line in Coconut source)
                            _coconut_match_check_0 = None  #107 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Repeated, 'Repeated', 1, ())  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #107 (line in Coconut source)

                    return f"repeated {renderType(tp)}"  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #108 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Map, 'Map', 2)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_9[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_9[1]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_0 = True  #108 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #108 (line in Coconut source)
                            _coconut_match_check_0 = None  #108 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Map, 'Map', 2, ())  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    key = _coconut_match_set_name_key  #108 (line in Coconut source)
                    value = _coconut_match_set_name_value  #108 (line in Coconut source)

                    return f"map<{renderType(key)}, {renderType(value)}>"  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #109 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_10  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #109 (line in Coconut source)

                    return _coconut_tail_call_of(type(tp).__name__.lower)()  #109 (line in Coconut source)



            if not _coconut_match_check_0:  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def renderType', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #101 (line in Coconut source)
            return None  #101 (line in Coconut source)

    _coconut_recursive_func_0 = renderType  #101 (line in Coconut source)



if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def renderValue(value: DotProtoValue) -> str:  #112 (line in Coconut source)
        """An option's value as it's written."""  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(Identifier, 1)[0] or Identifier) or _coconut.isinstance(value, _coconut.unhandled_data_type(StringLit, 1)[0] or StringLit) or _coconut.isinstance(value, _coconut.unhandled_data_type(BoolLit, 1)[0] or BoolLit) or _coconut.isinstance(value, _coconut.unhandled_data_type(IntLit, 1)[0] or IntLit) or _coconut.isinstance(value, _coconut.unhandled_data_type(FloatLit, 1)[0] or FloatLit) or _coconut.isinstance(value, _coconut.unhandled_data_type(Aggregate, 1)[0] or Aggregate):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(value)  #112 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Identifier, 'Identifier', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, FloatLit, 'FloatLit', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Aggregate, 'Aggregate', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut.isinstance(value, Identifier):  #115 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Identifier)(value))[0]  #115 (line in Coconut source)
            return identifierText(name)  #115 (line in Coconut source)
        if _coconut.isinstance(value, StringLit):  #116 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(StringLit)(value))[0]  #116 (line in Coconut source)
            return _quoted(s)  #116 (line in Coconut source)
        if _coconut.isinstance(value, BoolLit):  #117 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(BoolLit)(value))[0]  #117 (line in Coconut source)
            return str(_coconut_case_x_0).lower()  #117 (line in Coconut source)
        if _coconut.isinstance(value, IntLit):  #118 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(IntLit)(value))[0]  #118 (line in Coconut source)
            return str(n)  #118 (line in Coconut source)
        if _coconut.isinstance(value, FloatLit):  #119 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(FloatLit)(value))[0]  #119 (line in Coconut source)
            return repr(_coconut_case_x_1)  #119 (line in Coconut source)
        if _coconut.isinstance(value, Aggregate):  #120 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Aggregate)(value))[0]  #120 (line in Coconut source)
            return f"{{{text}}}"  #120 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'DotProtoValue', "return": 'str'})  #112 (line in Coconut source)
    def renderValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """An option's value as it's written."""  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Identifier if TYPE_CHECKING or _coconut_type(Identifier) is _coconut_type else _coconut_checkable(Identifier)):  #115 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Identifier, 'Identifier', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_12[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #115 (line in Coconut source)
                        _coconut_match_check_1 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Identifier, 'Identifier', 1, ())  #115 (line in Coconut source)
            if _coconut_match_check_1:  #115 (line in Coconut source)
                name = _coconut_match_set_name_name  #115 (line in Coconut source)

                return _coconut_tail_call_of(identifierText)(name)  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, StringLit if TYPE_CHECKING or _coconut_type(StringLit) is _coconut_type else _coconut_checkable(StringLit)):  #116 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, StringLit, 'StringLit', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_14[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #116 (line in Coconut source)
                        _coconut_match_check_1 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, StringLit, 'StringLit', 1, ())  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                s = _coconut_match_set_name_s  #116 (line in Coconut source)

                return _coconut_tail_call_of(_quoted)(s)  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, BoolLit if TYPE_CHECKING or _coconut_type(BoolLit) is _coconut_type else _coconut_checkable(BoolLit)):  #117 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #117 (line in Coconut source)
                        _coconut_match_check_1 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, BoolLit, 'BoolLit', 1, ())  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)

                return _coconut_tail_call_of(str(x).lower)()  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, IntLit if TYPE_CHECKING or _coconut_type(IntLit) is _coconut_type else _coconut_checkable(IntLit)):  #118 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, IntLit, 'IntLit', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_18[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #118 (line in Coconut source)
                        _coconut_match_check_1 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, IntLit, 'IntLit', 1, ())  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                n = _coconut_match_set_name_n  #118 (line in Coconut source)

                return str(n)  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, FloatLit if TYPE_CHECKING or _coconut_type(FloatLit) is _coconut_type else _coconut_checkable(FloatLit)):  #119 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, FloatLit, 'FloatLit', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #119 (line in Coconut source)
                        _coconut_match_check_1 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, FloatLit, 'FloatLit', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)

                return repr(x)  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Aggregate if TYPE_CHECKING or _coconut_type(Aggregate) is _coconut_type else _coconut_checkable(Aggregate)):  #120 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Aggregate, 'Aggregate', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_22[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #120 (line in Coconut source)
                        _coconut_match_check_1 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Aggregate, 'Aggregate', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                text = _coconut_match_set_name_text  #120 (line in Coconut source)

                return f"{{{text}}}"  #120 (line in Coconut source)



        if not _coconut_match_check_1:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #112 (line in Coconut source)




_ESCAPED: T.Dict[str, str] = {"\n": "\\n", "\\": "\\\\", "\0": "\\x00", '"': '\\"'}  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


def _quoted(s: str) -> str:  #126 (line in Coconut source)
    return f'"{"".join([_ESCAPED.get(c, c) for c in s])}"'  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #126 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def _import(x: DotProtoImport) -> str:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(DotProtoImport, 2)[0] or DotProtoImport):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(x)  #129 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, DotProtoImport, 'DotProtoImport', 2)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut.isinstance(x, DotProtoImport):  #131 (line in Coconut source)
            kind = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoImport)(x))[0]  #131 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoImport)(x))[1]  #131 (line in Coconut source)
            return " ".join(["import", *([kind,] if kind else []), _quoted(path)]) + ";"  #132 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'DotProtoImport', "return": 'str'})  #129 (line in Coconut source)
    def _import(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_2:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, DotProtoImport if TYPE_CHECKING or _coconut_type(DotProtoImport) is _coconut_type else _coconut_checkable(DotProtoImport)):  #131 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, DotProtoImport, 'DotProtoImport', 2)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_24[0]  #131 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_24[1]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_2 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #131 (line in Coconut source)
                        _coconut_match_check_2 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, DotProtoImport, 'DotProtoImport', 2, ())  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #131 (line in Coconut source)
                path = _coconut_match_set_name_path  #131 (line in Coconut source)

                return " ".join(["import", *([kind,] if kind else []), _quoted(path)]) + ";"  #132 (line in Coconut source)



        if not _coconut_match_check_2:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _import', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #129 (line in Coconut source)




def _assigned(option: DotProtoOption) -> str:  #135 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_value_0 = option  #137 (line in Coconut source)


    return f"{identifierText(_coconut_where_name_0)} = {renderValue(_coconut_where_value_0)}"  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assigned)  #135 (line in Coconut source)


def _option(option: DotProtoOption) -> str:  #140 (line in Coconut source)
    return f"option {_assigned(option)};"  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #140 (line in Coconut source)


def _annotation(options: _coconut.typing.Sequence[DotProtoOption]) -> str:  #143 (line in Coconut source)
    return f" [{', '.join(map(_assigned, options))}]" if options else ""  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotation)  #143 (line in Coconut source)


def _comment(comment: str) -> T.List[str]:  #147 (line in Coconut source)
    return [f"// {line}".rstrip() for line in comment.splitlines()]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment)  #147 (line in Coconut source)


def _indented(lines: _coconut.typing.Iterable[str]) -> T.List[str]:  #151 (line in Coconut source)
    return ["  " + line for line in lines]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #151 (line in Coconut source)


def _block(comment: str, header: str, body: _coconut.typing.Iterable[str]) -> T.List[str]:  #154 (line in Coconut source)
    return [*_comment(comment), header + " {", *_indented(body), "}"]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #154 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _definition(options: RenderingOptions, definition: DotProtoDefinition) -> T.List[str]:  #158 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #158 (line in Coconut source)
            if _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoMessage, 3)[0] or DotProtoMessage) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoEnum, 3)[0] or DotProtoEnum) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoService, 3)[0] or DotProtoService):  #158 (line in Coconut source)
                pass  #158 (line in Coconut source)
            else:  #158 (line in Coconut source)
                _coconut.match_must_be_total(definition)  #158 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoMessage):  #160 (line in Coconut source)
            _coconut_case_comment_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[0]  #160 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[1]  #160 (line in Coconut source)
            _coconut_case_parts_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[2]  #160 (line in Coconut source)
            return _block(  #160 (line in Coconut source)
                _coconut_case_comment_0,  #161 (line in Coconut source)
                f"message {identifierText(_coconut_case_name_0)}",  #162 (line in Coconut source)
                flatten(map(_coconut_partial(_message_part, options, _coconut_case_name_0), _coconut_case_parts_0)))  #163 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoEnum):  #165 (line in Coconut source)
            _coconut_case_comment_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[0]  #165 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[1]  #165 (line in Coconut source)
            _coconut_case_parts_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[2]  #165 (line in Coconut source)
            return _block(  #165 (line in Coconut source)
                _coconut_case_comment_1, f"enum {identifierText(_coconut_case_name_1)}", map(_coconut_partial(_enum_part, options, _coconut_case_name_1), _coconut_case_parts_1))  #166 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoService):  #168 (line in Coconut source)
            _coconut_case_comment_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[0]  #168 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[1]  #168 (line in Coconut source)
            _coconut_case_parts_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[2]  #168 (line in Coconut source)
            return _block(  #168 (line in Coconut source)
                _coconut_case_comment_2, f"service {identifierText(_coconut_case_name_2)}", flatten(map(_service_part, _coconut_case_parts_2)))  #169 (line in Coconut source)


        raise _coconut.NotImplementedError  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('2 options, definition', {"options": 'RenderingOptions', "definition": 'DotProtoDefinition', "return": 'T.List[str]'})  #158 (line in Coconut source)
    def _definition(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_3:  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DotProtoMessage if TYPE_CHECKING or _coconut_type(DotProtoMessage) is _coconut_type else _coconut_checkable(DotProtoMessage)):  #160 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_26[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[1]  #160 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_26[2]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_3 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #160 (line in Coconut source)
                        _coconut_match_check_3 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_25, DotProtoMessage, 'DotProtoMessage', 3, ())  #160 (line in Coconut source)
            if _coconut_match_check_3:  #160 (line in Coconut source)
                options = _coconut_match_set_name_options  #160 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #160 (line in Coconut source)
                name = _coconut_match_set_name_name  #160 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #160 (line in Coconut source)

                return _coconut_tail_call_of(_block)(  #160 (line in Coconut source)
                    comment,  #161 (line in Coconut source)
                    f"message {identifierText(name)}",  #162 (line in Coconut source)
                    flatten(map(_coconut_partial(_message_part, options, name), parts)))  #163 (line in Coconut source)

        if not _coconut_match_check_3:  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, DotProtoEnum if TYPE_CHECKING or _coconut_type(DotProtoEnum) is _coconut_type else _coconut_checkable(DotProtoEnum)):  #165 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_28[0]  #165 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_28[1]  #165 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_28[2]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_3 = True  #165 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #165 (line in Coconut source)
                        _coconut_match_check_3 = None  #165 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_27, DotProtoEnum, 'DotProtoEnum', 3, ())  #165 (line in Coconut source)
            if _coconut_match_check_3:  #165 (line in Coconut source)
                options = _coconut_match_set_name_options  #165 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #165 (line in Coconut source)
                name = _coconut_match_set_name_name  #165 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #165 (line in Coconut source)

                return _coconut_tail_call_of(_block)(  #165 (line in Coconut source)
                    comment, f"enum {identifierText(name)}", map(_coconut_partial(_enum_part, options, name), parts))  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2:  #168 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, DotProtoService if TYPE_CHECKING or _coconut_type(DotProtoService) is _coconut_type else _coconut_checkable(DotProtoService)):  #168 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_30[0]  #168 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_30[1]  #168 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_30[2]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_3 = True  #168 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #168 (line in Coconut source)
                        _coconut_match_check_3 = None  #168 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_29, DotProtoService, 'DotProtoService', 3, ())  #168 (line in Coconut source)
            if _coconut_match_check_3:  #168 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #168 (line in Coconut source)
                name = _coconut_match_set_name_name  #168 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #168 (line in Coconut source)

                return _coconut_tail_call_of(_block)(  #168 (line in Coconut source)
                    comment, f"service {identifierText(name)}", flatten(map(_service_part, parts)))  #169 (line in Coconut source)



        if not _coconut_match_check_3:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _definition', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #158 (line in Coconut source)




if TYPE_CHECKING:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def _message_part(options: RenderingOptions, message: DotProtoIdentifier, part: DotProtoMessagePart) -> T.List[str]:  #173 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #173 (line in Coconut source)
            if _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoMessageField, 1)[0] or DotProtoMessageField) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoMessageDefinition, 1)[0] or DotProtoMessageDefinition) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoMessageReserved, 1)[0] or DotProtoMessageReserved) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoMessageOption, 1)[0] or DotProtoMessageOption) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoMessageOneOf, 2)[0] or DotProtoMessageOneOf):  #173 (line in Coconut source)
                pass  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                _coconut.match_must_be_total(part)  #173 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, DotProtoMessageField, 'DotProtoMessageField', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, DotProtoMessageDefinition, 'DotProtoMessageDefinition', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, DotProtoMessageReserved, 'DotProtoMessageReserved', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, DotProtoMessageOption, 'DotProtoMessageOption', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageField):  #179 (line in Coconut source)
            field = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageField)(part))[0]  #179 (line in Coconut source)
            return _field(options, message, field)  #179 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageDefinition):  #180 (line in Coconut source)
            definition = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageDefinition)(part))[0]  #180 (line in Coconut source)
            return _definition(  #180 (line in Coconut source)
                options, definition)  #181 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageReserved):  #183 (line in Coconut source)
            _coconut_case_fields_20 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageReserved)(part))[0]  #183 (line in Coconut source)
            return [_reserved(_coconut_case_fields_20),]  #183 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageOption):  #184 (line in Coconut source)
            option = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOption)(part))[0]  #184 (line in Coconut source)
            return [_option(option),]  #184 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageOneOf):  #185 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOneOf)(part))[0]  #185 (line in Coconut source)
            _coconut_case_fields_21 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOneOf)(part))[1]  #185 (line in Coconut source)
            return _block(  #185 (line in Coconut source)
                "",  #186 (line in Coconut source)
                f"oneof {identifierText(name)}",  #187 (line in Coconut source)
                flatten(map(_coconut_partial(_field, options, message), _coconut_case_fields_21)))  #188 (line in Coconut source)


        raise _coconut.NotImplementedError  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    @_coconut_match_params('3 options, message, part', {"options": 'RenderingOptions', "message": 'DotProtoIdentifier', "part": 'DotProtoMessagePart', "return": 'T.List[str]'})  #173 (line in Coconut source)
    def _message_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #173 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
        if not _coconut_match_check_4:  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("message" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_args[1]  #179 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, DotProtoMessageField if TYPE_CHECKING or _coconut_type(DotProtoMessageField) is _coconut_type else _coconut_checkable(DotProtoMessageField)):  #179 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, DotProtoMessageField, 'DotProtoMessageField', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_32[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #179 (line in Coconut source)
                        _coconut_match_check_4 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_31, DotProtoMessageField, 'DotProtoMessageField', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_4:  #179 (line in Coconut source)
                options = _coconut_match_set_name_options  #179 (line in Coconut source)
                message = _coconut_match_set_name_message  #179 (line in Coconut source)
                field = _coconut_match_set_name_field  #179 (line in Coconut source)

                return _coconut_tail_call_of(_field)(options, message, field)  #179 (line in Coconut source)

        if not _coconut_match_check_4:  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, DotProtoMessageDefinition if TYPE_CHECKING or _coconut_type(DotProtoMessageDefinition) is _coconut_type else _coconut_checkable(DotProtoMessageDefinition)):  #180 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, DotProtoMessageDefinition, 'DotProtoMessageDefinition', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #180 (line in Coconut source)
                        _coconut_match_set_name_definition = _coconut_match_temp_34[0]  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_4 = True  #180 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #180 (line in Coconut source)
                        _coconut_match_check_4 = None  #180 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_33, DotProtoMessageDefinition, 'DotProtoMessageDefinition', 1, ())  #180 (line in Coconut source)
            if _coconut_match_check_4:  #180 (line in Coconut source)
                options = _coconut_match_set_name_options  #180 (line in Coconut source)
                definition = _coconut_match_set_name_definition  #180 (line in Coconut source)

                return _coconut_tail_call_of(_definition)(  #180 (line in Coconut source)
                    options, definition)  #181 (line in Coconut source)

        if not _coconut_match_check_4:  #183 (line in Coconut source)
            if _coconut_match_args_len == 3:  #183 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, DotProtoMessageReserved if TYPE_CHECKING or _coconut_type(DotProtoMessageReserved) is _coconut_type else _coconut_checkable(DotProtoMessageReserved)):  #183 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, DotProtoMessageReserved, 'DotProtoMessageReserved', 1)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_36[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_4 = True  #183 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #183 (line in Coconut source)
                        _coconut_match_check_4 = None  #183 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_35, DotProtoMessageReserved, 'DotProtoMessageReserved', 1, ())  #183 (line in Coconut source)
            if _coconut_match_check_4:  #183 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #183 (line in Coconut source)

                return [_reserved(fields),]  #183 (line in Coconut source)

        if not _coconut_match_check_4:  #184 (line in Coconut source)
            if _coconut_match_args_len == 3:  #184 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, DotProtoMessageOption if TYPE_CHECKING or _coconut_type(DotProtoMessageOption) is _coconut_type else _coconut_checkable(DotProtoMessageOption)):  #184 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, DotProtoMessageOption, 'DotProtoMessageOption', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_option = _coconut_match_temp_38[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_4 = True  #184 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #184 (line in Coconut source)
                        _coconut_match_check_4 = None  #184 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_37, DotProtoMessageOption, 'DotProtoMessageOption', 1, ())  #184 (line in Coconut source)
            if _coconut_match_check_4:  #184 (line in Coconut source)
                option = _coconut_match_set_name_option  #184 (line in Coconut source)

                return [_option(option),]  #184 (line in Coconut source)

        if not _coconut_match_check_4:  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("message" not in _coconut_match_kwargs):  #185 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_args[1]  #185 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, DotProtoMessageOneOf if TYPE_CHECKING or _coconut_type(DotProtoMessageOneOf) is _coconut_type else _coconut_checkable(DotProtoMessageOneOf)):  #185 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_40[0]  #185 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_40[1]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_4 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #185 (line in Coconut source)
                        _coconut_match_check_4 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_39, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2, ())  #185 (line in Coconut source)
            if _coconut_match_check_4:  #185 (line in Coconut source)
                options = _coconut_match_set_name_options  #185 (line in Coconut source)
                message = _coconut_match_set_name_message  #185 (line in Coconut source)
                name = _coconut_match_set_name_name  #185 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #185 (line in Coconut source)

                return _coconut_tail_call_of(_block)(  #185 (line in Coconut source)
                    "",  #186 (line in Coconut source)
                    f"oneof {identifierText(name)}",  #187 (line in Coconut source)
                    flatten(map(_coconut_partial(_field, options, message), fields)))  #188 (line in Coconut source)



        if not _coconut_match_check_4:  #173 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message_part', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #173 (line in Coconut source)




def _field(  #192 (line in Coconut source)
    options: RenderingOptions,  #193 (line in Coconut source)
    message: DotProtoIdentifier,  #194 (line in Coconut source)
    field: DotProtoField  #195 (line in Coconut source)
    ) -> T.List[str]:  #196 (line in Coconut source)
    _coconut_where_number_0, _coconut_where_tp_0, _coconut_where_name_1, _coconut_where_field_options_0, _coconut_where_comment_0 = field  #202 (line in Coconut source)


    return [  #197 (line in Coconut source)
        f"{renderType(_coconut_where_tp_0)} {options.roSelectorName(message, _coconut_where_name_1, _coconut_where_number_0)} = {_coconut_where_number_0}"  #198 (line in Coconut source)
        + f"{_annotation(_coconut_where_field_options_0)};",  #199 (line in Coconut source)
        *_indented(_comment(_coconut_where_comment_0))]  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #192 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _reserved_field(field: DotProtoReservedField) -> str:  #205 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #205 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.unhandled_data_type(SingleField, 1)[0] or SingleField) or _coconut.isinstance(field, _coconut.unhandled_data_type(FieldRange, 2)[0] or FieldRange) or _coconut.isinstance(field, _coconut.unhandled_data_type(ReservedIdentifier, 1)[0] or ReservedIdentifier):  #205 (line in Coconut source)
                pass  #205 (line in Coconut source)
            else:  #205 (line in Coconut source)
                _coconut.match_must_be_total(field)  #205 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, SingleField, 'SingleField', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, FieldRange, 'FieldRange', 2)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, ReservedIdentifier, 'ReservedIdentifier', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut.isinstance(field, SingleField):  #207 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(SingleField)(field))[0]  #207 (line in Coconut source)
            return str(n)  #207 (line in Coconut source)
        if _coconut.isinstance(field, FieldRange):  #208 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(FieldRange)(field))[0]  #208 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(FieldRange)(field))[1]  #208 (line in Coconut source)
            return f"{start} to {end}"  #208 (line in Coconut source)
        if _coconut.isinstance(field, ReservedIdentifier):  #209 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ReservedIdentifier)(field))[0]  #209 (line in Coconut source)
            return _quoted(name)  #209 (line in Coconut source)


        raise _coconut.NotImplementedError  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('1 field', {"field": 'DotProtoReservedField', "return": 'str'})  #205 (line in Coconut source)
    def _reserved_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_5:  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, SingleField if TYPE_CHECKING or _coconut_type(SingleField) is _coconut_type else _coconut_checkable(SingleField)):  #207 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, SingleField, 'SingleField', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_42[0]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_5 = True  #207 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #207 (line in Coconut source)
                        _coconut_match_check_5 = None  #207 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_41, SingleField, 'SingleField', 1, ())  #207 (line in Coconut source)
            if _coconut_match_check_5:  #207 (line in Coconut source)
                n = _coconut_match_set_name_n  #207 (line in Coconut source)

                return str(n)  #207 (line in Coconut source)

        if not _coconut_match_check_5:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, FieldRange if TYPE_CHECKING or _coconut_type(FieldRange) is _coconut_type else _coconut_checkable(FieldRange)):  #208 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, FieldRange, 'FieldRange', 2)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_44[0]  #208 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_44[1]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_5 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #208 (line in Coconut source)
                        _coconut_match_check_5 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_43, FieldRange, 'FieldRange', 2, ())  #208 (line in Coconut source)
            if _coconut_match_check_5:  #208 (line in Coconut source)
                start = _coconut_match_set_name_start  #208 (line in Coconut source)
                end = _coconut_match_set_name_end  #208 (line in Coconut source)

                return f"{start} to {end}"  #208 (line in Coconut source)

        if not _coconut_match_check_5:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, ReservedIdentifier if TYPE_CHECKING or _coconut_type(ReservedIdentifier) is _coconut_type else _coconut_checkable(ReservedIdentifier)):  #209 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, ReservedIdentifier, 'ReservedIdentifier', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_46[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_5 = True  #209 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #209 (line in Coconut source)
                        _coconut_match_check_5 = None  #209 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_45, ReservedIdentifier, 'ReservedIdentifier', 1, ())  #209 (line in Coconut source)
            if _coconut_match_check_5:  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)

                return _coconut_tail_call_of(_quoted)(name)  #209 (line in Coconut source)



        if not _coconut_match_check_5:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reserved_field', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #205 (line in Coconut source)




def _reserved(fields: _coconut.typing.Sequence[DotProtoReservedField]) -> str:  #212 (line in Coconut source)
    return f"reserved {', '.join(map(_reserved_field, fields))};"  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserved)  #212 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _enum_part(options: RenderingOptions, enum: DotProtoIdentifier, part: DotProtoEnumPart) -> str:  #216 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #216 (line in Coconut source)
            if _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoEnumField, 3)[0] or DotProtoEnumField) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoEnumReserved, 1)[0] or DotProtoEnumReserved) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoEnumOption, 1)[0] or DotProtoEnumOption):  #216 (line in Coconut source)
                pass  #216 (line in Coconut source)
            else:  #216 (line in Coconut source)
                _coconut.match_must_be_total(part)  #216 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, DotProtoEnumField, 'DotProtoEnumField', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, DotProtoEnumReserved, 'DotProtoEnumReserved', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, DotProtoEnumOption, 'DotProtoEnumOption', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoEnumField):  #222 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnumField)(part))[0]  #222 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnumField)(part))[1]  #222 (line in Coconut source)
            field_options = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnumField)(part))[2]  #222 (line in Coconut source)
            return f"{options.roEnumMemberName(enum, name)} = {value}{_annotation(field_options)};"  #223 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoEnumReserved):  #224 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnumReserved)(part))[0]  #224 (line in Coconut source)
            return _reserved(fields)  #224 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoEnumOption):  #225 (line in Coconut source)
            option = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnumOption)(part))[0]  #225 (line in Coconut source)
            return _option(option)  #225 (line in Coconut source)


        raise _coconut.NotImplementedError  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('3 options, enum, part', {"options": 'RenderingOptions', "enum": 'DotProtoIdentifier', "part": 'DotProtoEnumPart', "return": 'str'})  #216 (line in Coconut source)
    def _enum_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        if not _coconut_match_check_6:  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("enum" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_set_name_enum = _coconut_match_args[1]  #222 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, DotProtoEnumField if TYPE_CHECKING or _coconut_type(DotProtoEnumField) is _coconut_type else _coconut_checkable(DotProtoEnumField)):  #222 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, DotProtoEnumField, 'DotProtoEnumField', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_48[0]  #222 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_48[1]  #222 (line in Coconut source)
                        _coconut_match_set_name_field_options = _coconut_match_temp_48[2]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_6 = True  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #222 (line in Coconut source)
                        _coconut_match_check_6 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_47, DotProtoEnumField, 'DotProtoEnumField', 3, ())  #222 (line in Coconut source)
            if _coconut_match_check_6:  #222 (line in Coconut source)
                options = _coconut_match_set_name_options  #222 (line in Coconut source)
                enum = _coconut_match_set_name_enum  #222 (line in Coconut source)
                name = _coconut_match_set_name_name  #222 (line in Coconut source)
                value = _coconut_match_set_name_value  #222 (line in Coconut source)
                field_options = _coconut_match_set_name_field_options  #222 (line in Coconut source)

                return f"{options.roEnumMemberName(enum, name)} = {value}{_annotation(field_options)};"  #223 (line in Coconut source)

        if not _coconut_match_check_6:  #224 (line in Coconut source)
            if _coconut_match_args_len == 3:  #224 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, DotProtoEnumReserved if TYPE_CHECKING or _coconut_type(DotProtoEnumReserved) is _coconut_type else _coconut_checkable(DotProtoEnumReserved)):  #224 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, DotProtoEnumReserved, 'DotProtoEnumReserved', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_50[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_6 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #224 (line in Coconut source)
                        _coconut_match_check_6 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_49, DotProtoEnumReserved, 'DotProtoEnumReserved', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_6:  #224 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #224 (line in Coconut source)

                return _coconut_tail_call_of(_reserved)(fields)  #224 (line in Coconut source)

        if not _coconut_match_check_6:  #225 (line in Coconut source)
            if _coconut_match_args_len == 3:  #225 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, DotProtoEnumOption if TYPE_CHECKING or _coconut_type(DotProtoEnumOption) is _coconut_type else _coconut_checkable(DotProtoEnumOption)):  #225 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, DotProtoEnumOption, 'DotProtoEnumOption', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_option = _coconut_match_temp_52[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_6 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #225 (line in Coconut source)
                        _coconut_match_check_6 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_51, DotProtoEnumOption, 'DotProtoEnumOption', 1, ())  #225 (line in Coconut source)
            if _coconut_match_check_6:  #225 (line in Coconut source)
                option = _coconut_match_set_name_option  #225 (line in Coconut source)

                return _coconut_tail_call_of(_option)(option)  #225 (line in Coconut source)



        if not _coconut_match_check_6:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _enum_part', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #216 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def _service_part(part: DotProtoServicePart) -> T.List[str]:  #228 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #228 (line in Coconut source)
            if _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoServiceOption, 1)[0] or DotProtoServiceOption) or _coconut.isinstance(part, _coconut.unhandled_data_type(DotProtoServiceRPCMethod, 1)[0] or DotProtoServiceRPCMethod):  #228 (line in Coconut source)
                pass  #228 (line in Coconut source)
            else:  #228 (line in Coconut source)
                _coconut.match_must_be_total(part)  #228 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, DotProtoServiceOption, 'DotProtoServiceOption', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, DotProtoServiceRPCMethod, 'DotProtoServiceRPCMethod', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoServiceOption):  #230 (line in Coconut source)
            option = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoServiceOption)(part))[0]  #230 (line in Coconut source)
            return [_option(option),]  #230 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoServiceRPCMethod):  #231 (line in Coconut source)
            method = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoServiceRPCMethod)(part))[0]  #231 (line in Coconut source)
            return _method(method)  #231 (line in Coconut source)


        raise _coconut.NotImplementedError  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    @_coconut_match_params('1 part', {"part": 'DotProtoServicePart', "return": 'T.List[str]'})  #228 (line in Coconut source)
    def _service_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if not _coconut_match_check_7:  #230 (line in Coconut source)
            if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, DotProtoServiceOption if TYPE_CHECKING or _coconut_type(DotProtoServiceOption) is _coconut_type else _coconut_checkable(DotProtoServiceOption)):  #230 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, DotProtoServiceOption, 'DotProtoServiceOption', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #230 (line in Coconut source)
                        _coconut_match_set_name_option = _coconut_match_temp_54[0]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_7 = True  #230 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #230 (line in Coconut source)
                        _coconut_match_check_7 = None  #230 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_53, DotProtoServiceOption, 'DotProtoServiceOption', 1, ())  #230 (line in Coconut source)
            if _coconut_match_check_7:  #230 (line in Coconut source)
                option = _coconut_match_set_name_option  #230 (line in Coconut source)

                return [_option(option),]  #230 (line in Coconut source)

        if not _coconut_match_check_7:  #231 (line in Coconut source)
            if _coconut_match_args_len == 1:  #231 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #231 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, DotProtoServiceRPCMethod if TYPE_CHECKING or _coconut_type(DotProtoServiceRPCMethod) is _coconut_type else _coconut_checkable(DotProtoServiceRPCMethod)):  #231 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, DotProtoServiceRPCMethod, 'DotProtoServiceRPCMethod', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #231 (line in Coconut source)
                        _coconut_match_set_name_method = _coconut_match_temp_56[0]  #231 (line in Coconut source)
                        if not _coconut_match_kwargs:  #231 (line in Coconut source)
                            _coconut_match_check_7 = True  #231 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_56 is None:  #231 (line in Coconut source)
                        _coconut_match_check_7 = None  #231 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_55, DotProtoServiceRPCMethod, 'DotProtoServiceRPCMethod', 1, ())  #231 (line in Coconut source)
            if _coconut_match_check_7:  #231 (line in Coconut source)
                method = _coconut_match_set_name_method  #231 (line in Coconut source)

                return _coconut_tail_call_of(_method)(method)  #231 (line in Coconut source)



        if not _coconut_match_check_7:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _service_part', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #228 (line in Coconut source)




if TYPE_CHECKING:  #234 (line in Coconut source)
    def _method(method: RPCMethod) -> T.List[str]:  #234 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #234 (line in Coconut source)
            if _coconut.isinstance(method, _coconut.unhandled_data_type(RPCMethod, 6)[0] or RPCMethod):  #234 (line in Coconut source)
                pass  #234 (line in Coconut source)
            else:  #234 (line in Coconut source)
                _coconut.match_must_be_total(method)  #234 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, RPCMethod, 'RPCMethod', 6)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        if _coconut.isinstance(method, RPCMethod):  #237 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(  #238 (line in Coconut source)
                RPCMethod)(method))[0]  #237 (line in Coconut source)
            request = _coconut.data_fields_tuple(_coconut.fields_of(  #238 (line in Coconut source)
                RPCMethod)(method))[1]  #237 (line in Coconut source)
            request_streaming = _coconut.data_fields_tuple(_coconut.fields_of(  #238 (line in Coconut source)
                RPCMethod)(method))[2]  #237 (line in Coconut source)
            response = _coconut.data_fields_tuple(_coconut.fields_of(  #238 (line in Coconut source)
                RPCMethod)(method))[3]  #237 (line in Coconut source)
            response_streaming = _coconut.data_fields_tuple(_coconut.fields_of(  #238 (line in Coconut source)
                RPCMethod)(method))[4]  #237 (line in Coconut source)
            options = _coconut.data_fields_tuple(_coconut.fields_of(  #238 (line in Coconut source)
                RPCMethod)(method))[5]  #237 (line in Coconut source)
            _coconut_where_streamed_0 = lambda streaming, tp: (  #246 (line in Coconut source)
                "stream " if streaming else ""  #247 (line in Coconut source)
                ) + identifierText(tp)  #248 (line in Coconut source)
            _coconut_where_header_0 = (  #249 (line in Coconut source)
                f"rpc {identifierText(name)} ({_coconut_where_streamed_0(request_streaming, request)})"  #250 (line in Coconut source)
                + f" returns ({_coconut_where_streamed_0(response_streaming, response)})")  #251 (line in Coconut source)


            return (  #241 (line in Coconut source)
                [_coconut_where_header_0 + " {", *_indented(map(_option, options)), "}"]  #242 (line in Coconut source)
                if options  #243 (line in Coconut source)
                else [_coconut_where_header_0 + ";",])  #244 (line in Coconut source)

        raise _coconut.NotImplementedError  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_match_params('1 method', {"method": 'RPCMethod', "return": 'T.List[str]'})  #234 (line in Coconut source)
    def _method(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        if not _coconut_match_check_8:  #236 (line in Coconut source)
            if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, RPCMethod if TYPE_CHECKING or _coconut_type(  #236 (line in Coconut source)
                    RPCMethod) is _coconut_type else _coconut_checkable(RPCMethod)):  #237 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, RPCMethod, 'RPCMethod', 6)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_58[0]  #236 (line in Coconut source)
                        _coconut_match_set_name_request = _coconut_match_temp_58[1]  #236 (line in Coconut source)
                        _coconut_match_set_name_request_streaming = _coconut_match_temp_58[2]  #236 (line in Coconut source)
                        _coconut_match_set_name_response = _coconut_match_temp_58[3]  #236 (line in Coconut source)
                        _coconut_match_set_name_response_streaming = _coconut_match_temp_58[4]  #236 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_58[5]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_8 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #236 (line in Coconut source)
                        _coconut_match_check_8 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_57, RPCMethod, 'RPCMethod', 6, ())  #236 (line in Coconut source)
            if _coconut_match_check_8:  #236 (line in Coconut source)
                name = _coconut_match_set_name_name  #236 (line in Coconut source)
                request = _coconut_match_set_name_request  #236 (line in Coconut source)
                request_streaming = _coconut_match_set_name_request_streaming  #236 (line in Coconut source)
                response = _coconut_match_set_name_response  #236 (line in Coconut source)
                response_streaming = _coconut_match_set_name_response_streaming  #236 (line in Coconut source)
                options = _coconut_match_set_name_options  #236 (line in Coconut source)

                _coconut_where_streamed_0 = lambda streaming, tp: (  #246 (line in Coconut source)
                    "stream " if streaming else ""  #247 (line in Coconut source)
                    ) + identifierText(tp)  #248 (line in Coconut source)
                _coconut_where_header_0 = (f"rpc {identifierText(name)} ({_coconut_where_streamed_0(request_streaming, request)})"  #250 (line in Coconut source)
                    + f" returns ({_coconut_where_streamed_0(response_streaming, response)})")  #251 (line in Coconut source)


                return ([_coconut_where_header_0 + " {", *_indented(map(_option, options)), "}"]  #242 (line in Coconut source)
                    if options  #243 (line in Coconut source)
                    else [_coconut_where_header_0 + ";",])  #244 (line in Coconut source)


        if not _coconut_match_check_8:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _method', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #234 (line in Coconut source)




__all__ = [  #255 (line in Coconut source)
    "RenderingOptions",  #256 (line in Coconut source)
    "defRenderingOptions",  #257 (line in Coconut source)
    "toProtoFile",  #258 (line in Coconut source)
    "toProtoFileDef",  #259 (line in Coconut source)
    "packageFromDefs",  #260 (line in Coconut source)
    "renderType",  #261 (line in Coconut source)
    "renderValue"]  #262 (line in Coconut source)
