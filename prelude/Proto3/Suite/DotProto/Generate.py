#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cd8af39

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Proto3/Suite/DotProto/Generate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Suite.DotProto.Generate (the proto3-suite package): types from .proto files.
Haskell's compile-proto-file writes modules of them, and so does this:

    compileDotProtoFile(CompileArgs(["protos"], "shop/order.proto", "src"))

reads protos/shop/order.proto, and writes src/Shop/Order.coco. For

    message Order {
      string item = 1;
      optional sint32 amount = 3;
      State state = 4;
      enum State { OPEN = 0; SENT = 1; }
    }

that has

    @protoNamed(symbols=("OPEN", "SENT"), values=(0, 1))
    union Order_State:
        data Order_StateOPEN()
        data Order_StateSENT()


    data Order(
        item: str = "",
        amount: T.Annotated[sint32?, ProtoField(3)] = None,
        state: Enumerated[Order_State] = Order_StateOPEN(),
    )

A oneof is a union too, whose constructors are called after the message, the oneof,
and the field. A service is a record of functions from requests to IO actions, where
streams are iterables.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from pathlib import Path as _Path  #35 (line in Coconut source)
from pathlib import PurePosixPath as _PurePosixPath  #35 (line in Coconut source)
import re as _re  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    import typing as T  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    try:  #37 (line in Coconut source)
        T = _coconut.typing  #37 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #37 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #37 (line in Coconut source)

from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.source import declared  #40 (line in Coconut source)
from prelude.base.source import safe_name  #40 (line in Coconut source)
from prelude.base.types import Either  #41 (line in Coconut source)
from prelude.base.types import Left  #41 (line in Coconut source)
from prelude.base.types import Right  #41 (line in Coconut source)
from prelude.base.types import Unit  #41 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import BoolLit  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProto  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoDefinition  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnum  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumField  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoField  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoIdentifier  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessage  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageDefinition  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageField  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOneOf  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessagePart  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoOption  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoPrimType  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoService  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServiceRPCMethod  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoType  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Map  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Named  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Optional  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Prim  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Repeated  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import StringLit  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import identifierText  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Parsing import parseProtoWithFile  #68 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Rendering import renderType  #69 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #70 (line in Coconut source)


class CompileArgs(_coconut.NamedTuple("CompileArgs", [("includeDir", 'T.List[str]'), ("inputProto", 'str'), ("outputDir", 'str'), ("modulePrefix", 'str')])):  #73 (line in Coconut source)
    """
    data CompileArgs
    -- where .proto files are looked for, which one to compile, and where its module
    --  goes. Modules import each other as modulePrefix + "Shop.Order"
    """  #83 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('includeDir', 'inputProto', 'outputDir', 'modulePrefix')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        includeDir: T.List[str]  #73 (line in Coconut source)
        inputProto: str  #73 (line in Coconut source)
        outputDir: str  #73 (line in Coconut source)
        modulePrefix: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (includeDir, inputProto, outputDir, modulePrefix,) = _coconut.data_field_getters(4)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls,  #73 (line in Coconut source)
        includeDir: T.List[str],  #74 (line in Coconut source)
        inputProto: str,  #75 (line in Coconut source)
        outputDir: str,  #76 (line in Coconut source)
        modulePrefix: str=""):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (includeDir, inputProto, outputDir, modulePrefix))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #73 (line in Coconut source)
        _field_defaults = {"modulePrefix": __new__.__defaults__[0]}  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('includeDir', 'inputProto', 'outputDir', 'modulePrefix'))  #73 (line in Coconut source)

class CompileError(Exception):  #86 (line in Coconut source)
    """
    data CompileError
    """  #89 (line in Coconut source)


# Names:


def moduleName(path: str) -> str:  #95 (line in Coconut source)
    """A file's module: Shop.OrderItem for shop/order_item.proto."""  #96 (line in Coconut source)
    return ".".join(map(typeLikeName, _PurePosixPath(path).with_suffix("").parts))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moduleName)  #95 (line in Coconut source)


def typeLikeName(name: str) -> str:  #100 (line in Coconut source)
    """
    typeLikeName :: String -> String
    -- as FooBar, for foo_bar
    """  #104 (line in Coconut source)
    return "".join([part[:1].upper() + part[1:] for part in _re.split("[^a-zA-Z0-9]+", name)])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeLikeName)  #100 (line in Coconut source)


class _Entry(_coconut.NamedTuple("_Entry", [("name", 'str'), ("module", 'str'), ("first", '_coconut.typing.Optional[str]')])):  #108 (line in Coconut source)
    """
    What a message or an enum is called, in which module (none for the one that's
    being written), and an enum's first value.
    """  #112 (line in Coconut source)


    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('name', 'module', 'first')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        name: str  #108 (line in Coconut source)
        module: str  #108 (line in Coconut source)
        first: _coconut.typing.Optional[str]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, module, first,) = _coconut.data_field_getters(3)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'module', 'first'))  #108 (line in Coconut source)

if TYPE_CHECKING:  #115 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.Mapping[str, _Entry]')  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.Mapping[str, _Entry]', _coconut.globals())  #115 (line in Coconut source)



_BUILT_IN: _Names = {  #118 (line in Coconut source)
    f"google.protobuf.{name}": _Entry(as_, module, None)  #119 (line in Coconut source)
    for module, names in ((  #120 (line in Coconut source)
            "prelude.Data.Time.Clock",  #122 (line in Coconut source)
            (("Timestamp", "UTCTime"), ("Duration", "NominalDiffTime"))),  #123 (line in Coconut source)
        ("prelude.Proto3.Suite.Types", tuple(((x, x) for x in (  #125 (line in Coconut source)
            "DoubleValue", "FloatValue", "Int64Value", "UInt64Value", "Int32Value",  #126 (line in Coconut source)
            "UInt32Value", "BoolValue", "StringValue", "BytesValue", "Empty", "Any")))))  #127 (line in Coconut source)
    for name, as_ in names}  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _package(proto: DotProto) -> str:  #134 (line in Coconut source)
    if proto.protoPackage is None:  #135 (line in Coconut source)
        return ""  #135 (line in Coconut source)
    return _coconut_tail_call_of(identifierText)(proto.protoPackage)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_package)  #134 (line in Coconut source)


def _join(*parts: str) -> str:  #138 (line in Coconut source)
    return ".".join([part for part in parts if part])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #138 (line in Coconut source)


def _names_in(module: str, proto: DotProto) -> _Names:  #141 (line in Coconut source)
    return dict(  #142 (line in Coconut source)
        flatten((_entries(module, _package(proto), "", x) for x in proto.protoDefinitions)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #141 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    def _entries(module: str, scope: str, parent: str, definition: DotProtoDefinition) -> T.List[(_coconut.typing.Tuple[str, _Entry])]:  #147 (line in Coconut source)
        """The full names of a definition and of what's inside."""  #147 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #147 (line in Coconut source)
            if _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoEnum, 3)[0] or DotProtoEnum) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoMessage, 3)[0] or DotProtoMessage) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoService, 3)[0] or DotProtoService):  #147 (line in Coconut source)
                pass  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                _coconut.match_must_be_total(definition)  #147 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoEnum):  #155 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[1]  #155 (line in Coconut source)
            _coconut_case_parts_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[2]  #155 (line in Coconut source)
            _coconut_where_mine_0 = _nested(parent, _coconut_case_name_0)  #162 (line in Coconut source)
            return [(  #156 (line in Coconut source)
                    _join(scope, identifierText(_coconut_case_name_0)),  #158 (line in Coconut source)
                    _Entry(_coconut_where_mine_0, module, _values(_coconut_where_mine_0, _coconut_case_parts_0)[0][0])),]  #159 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoMessage):  #163 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[1]  #163 (line in Coconut source)
            _coconut_case_parts_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[2]  #163 (line in Coconut source)
            _coconut_where_inside_0 = _join(scope, identifierText(_coconut_case_name_1))  #171 (line in Coconut source)
            _coconut_where_mine_1 = _nested(parent, _coconut_case_name_1)  #172 (line in Coconut source)
            return [  #164 (line in Coconut source)
                (_coconut_where_inside_0, _Entry(_coconut_where_mine_1, module, None)),  #165 (line in Coconut source)
                *flatten(  #166 (line in Coconut source)
                    (_entries(module, _coconut_where_inside_0, _coconut_where_mine_1, x.definition)  #167 (line in Coconut source)
                    for x in _coconut_case_parts_1 if (isinstance)(x, DotProtoMessageDefinition)))]  #168 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoService):  #173 (line in Coconut source)
            return []  #173 (line in Coconut source)


        raise _coconut.NotImplementedError  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_match_params('4 module, scope, parent, definition', {"module": 'str', "scope": 'str', "parent": 'str', "definition": 'DotProtoDefinition', "return": 'T.List[(_coconut.typing.Tuple[str, _Entry])]'})  #147 (line in Coconut source)
    def _entries(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """The full names of a definition and of what's inside."""  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("module" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs) and ("parent" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_module = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #155 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DotProtoEnum if TYPE_CHECKING or _coconut_type(DotProtoEnum) is _coconut_type else _coconut_checkable(DotProtoEnum)):  #155 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[1]  #155 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_1[2]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #155 (line in Coconut source)
                        _coconut_match_check_0 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, DotProtoEnum, 'DotProtoEnum', 3, ())  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                module = _coconut_match_set_name_module  #155 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #155 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #155 (line in Coconut source)
                name = _coconut_match_set_name_name  #155 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #155 (line in Coconut source)

                _coconut_where_mine_0 = _nested(parent, name)  #162 (line in Coconut source)
                return [(_join(scope, identifierText(name)),  #158 (line in Coconut source)
                        _Entry(_coconut_where_mine_0, module, _values(_coconut_where_mine_0, parts)[0][0])),]  #159 (line in Coconut source)


        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("module" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs) and ("parent" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                _coconut_match_set_name_module = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #163 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #163 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, DotProtoMessage if TYPE_CHECKING or _coconut_type(DotProtoMessage) is _coconut_type else _coconut_checkable(DotProtoMessage)):  #163 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[1]  #163 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_3[2]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #163 (line in Coconut source)
                        _coconut_match_check_0 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, DotProtoMessage, 'DotProtoMessage', 3, ())  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                module = _coconut_match_set_name_module  #163 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #163 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #163 (line in Coconut source)
                name = _coconut_match_set_name_name  #163 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #163 (line in Coconut source)

                _coconut_where_inside_0 = _join(scope, identifierText(name))  #171 (line in Coconut source)
                _coconut_where_mine_1 = _nested(parent, name)  #172 (line in Coconut source)
                return [(_coconut_where_inside_0, _Entry(_coconut_where_mine_1, module, None)),  #165 (line in Coconut source)
                    *flatten(  #166 (line in Coconut source)
                        (_entries(module, _coconut_where_inside_0, _coconut_where_mine_1, x.definition)  #167 (line in Coconut source)
                        for x in parts if (isinstance)(x, DotProtoMessageDefinition)))]  #168 (line in Coconut source)


        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 4:  #173 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, DotProtoService if TYPE_CHECKING or _coconut_type(DotProtoService) is _coconut_type else _coconut_checkable(DotProtoService)):  #173 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #173 (line in Coconut source)
                        _coconut_match_check_0 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, DotProtoService, 'DotProtoService', 3, ())  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)

                return []  #173 (line in Coconut source)



        if not _coconut_match_check_0:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _entries', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #147 (line in Coconut source)




def _nested(parent: str, name: DotProtoIdentifier) -> str:  #176 (line in Coconut source)
    """
    nestedTypeName :: DotProtoIdentifier -> String -> m String
    """  #179 (line in Coconut source)
    _coconut_where_mine_2 = typeLikeName(identifierText(name))  #181 (line in Coconut source)


    return f"{parent}_{_coconut_where_mine_2}" if parent else _coconut_where_mine_2  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #176 (line in Coconut source)


def _values(enum: str, parts: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str, int])]:  #184 (line in Coconut source)
    """An enum's constructors, symbols, and numbers."""  #185 (line in Coconut source)
    found = [  #186 (line in Coconut source)
        (enum + symbol, symbol, part.value)  #187 (line in Coconut source)
        for part in parts if (isinstance)(part, DotProtoEnumField)  #188 (line in Coconut source)
        for symbol in [identifierText(part.name),]]  #189 (line in Coconut source)
    if not found or found[0][2] != 0:  #191 (line in Coconut source)
        raise CompileError(f"{enum}'s first value has to be there, and to be 0")  #192 (line in Coconut source)
    return found  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #184 (line in Coconut source)


def _resolve(names: _Names, scope: str, name: DotProtoIdentifier) -> _Entry:  #196 (line in Coconut source)
    """What a name means, which is looked for from the inside to the outside."""  #197 (line in Coconut source)
    text = identifierText(name)  #198 (line in Coconut source)
    parts = scope.split(".")  #199 (line in Coconut source)
    candidates = [text[1:],] if text.startswith(".") else [  #200 (line in Coconut source)
        _join(*parts[:n], text) for n in range(len(parts), -1, -1)]  #201 (line in Coconut source)
    found = [names[x] for x in candidates if x in names]  #203 (line in Coconut source)
    if not found:  #204 (line in Coconut source)
        raise CompileError(f"there's no {text} in {scope or 'the file'}")  #205 (line in Coconut source)
    return found[0]  #206 (line in Coconut source)


# Types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #196 (line in Coconut source)


_PRIMITIVES: T.Dict[str, (_coconut.typing.Tuple[str, str])] = {  #212 (line in Coconut source)
    "int64": ("int", "0"), "double": ("float", "0.0"), "float": ("float32", "0.0"),  #213 (line in Coconut source)
    "bool": ("bool", "False"), "string": ("str", '""'), "bytes": ("bytes", 'b""')}  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


class _Scope(_coconut.NamedTuple("_Scope", [("names", '_Names'), ("full", 'str'), ("mine", 'str')])):  #218 (line in Coconut source)
    """What can be used, and where: a message's full name, and the name of its type."""  #219 (line in Coconut source)


    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('names', 'full', 'mine')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        names: _Names  #218 (line in Coconut source)
        full: str  #218 (line in Coconut source)
        mine: str  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, full, mine,) = _coconut.data_field_getters(3)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'full', 'mine'))  #218 (line in Coconut source)

if TYPE_CHECKING:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def _prim(scope: _Scope, tp: DotProtoPrimType) -> (_coconut.typing.Tuple[str, str]):  #222 (line in Coconut source)
        """What a value's type is called, and what its default is."""  #222 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Named, 'Named', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut.isinstance(tp, Named):  #225 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Named)(tp))[0]  #225 (line in Coconut source)
            _coconut_where_entry_0 = _resolve(scope.names, scope.full, name)  #230 (line in Coconut source)
            return ((_coconut_where_entry_0.name, "None") if _is_wrapper(_coconut_where_entry_0)  #226 (line in Coconut source)
                else (f"{_coconut_where_entry_0.name}?", "None") if _coconut_where_entry_0.first is None  #227 (line in Coconut source)
                else (f"Enumerated[{_coconut_where_entry_0.name}]", f"{_coconut_where_entry_0.first}()"))  #228 (line in Coconut source)

        return _PRIMITIVES.get(renderType(tp), (renderType(tp), "0"))  #231 (line in Coconut source)


else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_match_params('0 scope, tp', {"scope": '_Scope', "tp": 'DotProtoPrimType', "return": '(_coconut.typing.Tuple[str, str])'})  #222 (line in Coconut source)
    def _prim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """What a value's type is called, and what its default is."""  #222 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_1:  #225 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Named if TYPE_CHECKING or _coconut_type(Named) is _coconut_type else _coconut_checkable(Named)):  #225 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Named, 'Named', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_1 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #225 (line in Coconut source)
                        _coconut_match_check_1 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Named, 'Named', 1, ())  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #225 (line in Coconut source)
                name = _coconut_match_set_name_name  #225 (line in Coconut source)

                _coconut_where_entry_0 = _resolve(scope.names, scope.full, name)  #230 (line in Coconut source)
                return ((_coconut_where_entry_0.name, "None") if _is_wrapper(_coconut_where_entry_0)  #226 (line in Coconut source)
                    else (f"{_coconut_where_entry_0.name}?", "None") if _coconut_where_entry_0.first is None  #227 (line in Coconut source)
                    else (f"Enumerated[{_coconut_where_entry_0.name}]", f"{_coconut_where_entry_0.first}()"))  #228 (line in Coconut source)


        if not _coconut_match_check_1:  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #231 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #231 (line in Coconut source)

                return _coconut_tail_call_of(_PRIMITIVES.get)(renderType(tp), (renderType(tp), "0"))  #231 (line in Coconut source)



        if not _coconut_match_check_1:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prim', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #222 (line in Coconut source)




@_coconut_tco  #234 (line in Coconut source)
def _is_wrapper(entry: _Entry) -> bool:  #234 (line in Coconut source)
    """Whether it's one of google.protobuf's types that can be None already."""  #235 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        return entry.module == "prelude.Proto3.Suite.Types" and entry.name.endswith("Value")  #236 (line in Coconut source)
    else:  #236 (line in Coconut source)
        _coconut_tail_operand_0 = entry.module == "prelude.Proto3.Suite.Types"  #236 (line in Coconut source)
        if not _coconut_tail_operand_0:  #236 (line in Coconut source)
            return _coconut_tail_operand_0  #236 (line in Coconut source)
        return _coconut_tail_call_of(entry.name.endswith)("Value")  #236 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_wrapper)  #234 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _bare(scope: _Scope, tp: DotProtoPrimType) -> str:  #239 (line in Coconut source)
    return _coconut_tail_call_of(_prim(scope, tp)[0].rstrip)("?")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bare)  #239 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _type(scope: _Scope, tp: DotProtoType) -> (_coconut.typing.Tuple[str, str]):  #242 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #242 (line in Coconut source)
            if _coconut.isinstance(tp, _coconut.unhandled_data_type(Prim, 1)[0] or Prim) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Optional, 1)[0] or Optional) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Repeated, 1)[0] or Repeated) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Map, 2)[0] or Map):  #242 (line in Coconut source)
                pass  #242 (line in Coconut source)
            else:  #242 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #242 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Repeated, 'Repeated', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Map, 'Map', 2)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut.isinstance(tp, Prim):  #244 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prim)(tp))[0]  #244 (line in Coconut source)
            return _prim(scope, _coconut_case_tp_0)  #244 (line in Coconut source)
        if _coconut.isinstance(tp, Optional):  #245 (line in Coconut source)
            _coconut_case_tp_1 = _coconut.data_fields_tuple(_coconut.fields_of(Optional)(tp))[0]  #245 (line in Coconut source)
            return (_bare(scope, _coconut_case_tp_1) + "?", "None")  #245 (line in Coconut source)
        if _coconut.isinstance(tp, Repeated):  #246 (line in Coconut source)
            _coconut_case_tp_2 = _coconut.data_fields_tuple(_coconut.fields_of(Repeated)(tp))[0]  #246 (line in Coconut source)
            return (_bare(scope, _coconut_case_tp_2) + "[]", "[]")  #246 (line in Coconut source)
        if _coconut.isinstance(tp, Map):  #247 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(Map)(tp))[0]  #247 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Map)(tp))[1]  #247 (line in Coconut source)
            return (f"T.Mapping[{_bare(scope, key)}, {_bare(scope, value)}]", "frozendict()")  #248 (line in Coconut source)


        raise _coconut.NotImplementedError  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('2 scope, tp', {"scope": '_Scope', "tp": 'DotProtoType', "return": '(_coconut.typing.Tuple[str, str])'})  #242 (line in Coconut source)
    def _type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        if not _coconut_match_check_2:  #244 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #244 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Prim if TYPE_CHECKING or _coconut_type(Prim) is _coconut_type else _coconut_checkable(Prim)):  #244 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #244 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_10[0]  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_2 = True  #244 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #244 (line in Coconut source)
                        _coconut_match_check_2 = None  #244 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Prim, 'Prim', 1, ())  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #244 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #244 (line in Coconut source)

                return _coconut_tail_call_of(_prim)(scope, tp)  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #245 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Optional if TYPE_CHECKING or _coconut_type(Optional) is _coconut_type else _coconut_checkable(Optional)):  #245 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_12[0]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_2 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #245 (line in Coconut source)
                        _coconut_match_check_2 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Optional, 'Optional', 1, ())  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #245 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #245 (line in Coconut source)

                return (_bare(scope, tp) + "?", "None")  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #246 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Repeated if TYPE_CHECKING or _coconut_type(Repeated) is _coconut_type else _coconut_checkable(Repeated)):  #246 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Repeated, 'Repeated', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #246 (line in Coconut source)
                        _coconut_match_check_2 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Repeated, 'Repeated', 1, ())  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #246 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #246 (line in Coconut source)

                return (_bare(scope, tp) + "[]", "[]")  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #247 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #247 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Map, 'Map', 2)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_16[0]  #247 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_16[1]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #247 (line in Coconut source)
                        _coconut_match_check_2 = None  #247 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Map, 'Map', 2, ())  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #247 (line in Coconut source)
                key = _coconut_match_set_name_key  #247 (line in Coconut source)
                value = _coconut_match_set_name_value  #247 (line in Coconut source)

                return (f"T.Mapping[{_bare(scope, key)}, {_bare(scope, value)}]", "frozendict()")  #248 (line in Coconut source)



        if not _coconut_match_check_2:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #242 (line in Coconut source)




def _annotated(  #251 (line in Coconut source)
    tp: str,  #252 (line in Coconut source)
    number: _coconut.typing.Optional[int],  #253 (line in Coconut source)
    name: str,  #254 (line in Coconut source)
    field: DotProtoField  #255 (line in Coconut source)
    ) -> str:  #256 (line in Coconut source)
    """A type, with what it doesn't say about its field."""  #257 (line in Coconut source)
    _coconut_where_original_0 = identifierText(field.dotProtoFieldName)  #259 (line in Coconut source)
    _coconut_where_infos_0 = [*([]  #260 (line in Coconut source)
            if number == field.dotProtoFieldNumber  #263 (line in Coconut source)
            else [str(field.dotProtoFieldNumber),]),  #264 (line in Coconut source)
        *([] if name == _coconut_where_original_0 else [f"name={_coconut_where_original_0!r}",]), *(  #266 (line in Coconut source)
            f"jsonName={option.dotProtoOptionValue.string!r}"  #268 (line in Coconut source)
            for option in field.dotProtoFieldOptions  #269 (line in Coconut source)
            if _is_option("json_name", option)  #270 (line in Coconut source)
            and (isinstance)(option.dotProtoOptionValue, StringLit)), *(  #271 (line in Coconut source)
            "packed=False" for option in field.dotProtoFieldOptions  #274 (line in Coconut source)
            if _is_option("packed", option)  #275 (line in Coconut source)
            and option.dotProtoOptionValue == BoolLit(False))]  #276 (line in Coconut source)


    return f"T.Annotated[{tp}, ProtoField({', '.join(_coconut_where_infos_0)})]" if _coconut_where_infos_0 else tp  #258 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotated)  #251 (line in Coconut source)


def _is_option(name: str, option: DotProtoOption) -> bool:  #281 (line in Coconut source)
    return identifierText(option.dotProtoOptionIdentifier) == name  #282 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_option)  #281 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    def _definitions(names: _Names, scope: str, parent: str, definition: DotProtoDefinition) -> T.List[str]:  #288 (line in Coconut source)
        """A definition's code, after that of everything inside of it."""  #288 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #288 (line in Coconut source)
            if _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoEnum, 3)[0] or DotProtoEnum) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoMessage, 3)[0] or DotProtoMessage) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoService, 3)[0] or DotProtoService):  #288 (line in Coconut source)
                pass  #288 (line in Coconut source)
            else:  #288 (line in Coconut source)
                _coconut.match_must_be_total(definition)  #288 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #296 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoEnum):  #296 (line in Coconut source)
            _coconut_case_comment_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[0]  #296 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[1]  #296 (line in Coconut source)
            _coconut_case_parts_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[2]  #296 (line in Coconut source)
            _coconut_where_mine_3 = _nested(parent, _coconut_case_name_2)  #303 (line in Coconut source)
            _coconut_where_original_1 = identifierText(_coconut_case_name_2)  #304 (line in Coconut source)
            _coconut_where_values_0 = _values(_coconut_where_mine_3, _coconut_case_parts_2)  #305 (line in Coconut source)
            _coconut_where_arguments_0 = [  #306 (line in Coconut source)
                *([f'"{_coconut_where_original_1}"',] if _coconut_where_mine_3 != _coconut_where_original_1 and not parent else []),  #307 (line in Coconut source)
                f"""symbols={_tuple([f'"{symbol}"' for _, symbol, _ in _coconut_where_values_0])}""",  #308 (line in Coconut source)
                f"values={_tuple([str(n) for _, _, n in _coconut_where_values_0])}"]  #309 (line in Coconut source)
            return ["\n".join([  #297 (line in Coconut source)
                f"@protoNamed({', '.join(_coconut_where_arguments_0)})",  #298 (line in Coconut source)
                f"union {declared(_coconut_where_mine_3)}:",  #299 (line in Coconut source)
                *_docstring(_coconut_case_comment_0),  #300 (line in Coconut source)
                *(f"    data {con}()" for con, _, _ in _coconut_where_values_0)]),]  #301 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoMessage):  #311 (line in Coconut source)
            _coconut_case_comment_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[0]  #311 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[1]  #311 (line in Coconut source)
            _coconut_case_parts_3 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[2]  #311 (line in Coconut source)
            _coconut_where_original_2 = identifierText(_coconut_case_name_3)  #323 (line in Coconut source)
            _coconut_where_inside_1 = _Scope(names, _join(scope, _coconut_where_original_2), _nested(parent, _coconut_case_name_3))  #324 (line in Coconut source)
            return [  #312 (line in Coconut source)
                *flatten(  #313 (line in Coconut source)
                    (_definitions(names, _coconut_where_inside_1.full, _coconut_where_inside_1.mine, part.definition)  #314 (line in Coconut source)
                    for part in _coconut_case_parts_3 if (isinstance)(part, DotProtoMessageDefinition))), *(  #315 (line in Coconut source)
                    _one_of(_coconut_where_inside_1, part) for part in _coconut_case_parts_3 if  #318 (line in Coconut source)
                    (isinstance)(part, DotProtoMessageOneOf) and part.fields),  #319 (line in Coconut source)
                _message(_coconut_where_inside_1, _coconut_where_original_2, parent, _coconut_case_comment_1, _coconut_case_parts_3)]  #321 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoService):  #325 (line in Coconut source)
            _coconut_case_comment_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[0]  #325 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[1]  #325 (line in Coconut source)
            _coconut_case_parts_4 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[2]  #325 (line in Coconut source)
            return ["\n".join([  #326 (line in Coconut source)
                f"data {declared(typeLikeName(identifierText(_coconut_case_name_4)))}(", *(  #327 (line in Coconut source)
                    "    " + _method(_Scope(names, scope, ""), part.method)  #329 (line in Coconut source)
                    for part in _coconut_case_parts_4 if (isinstance)(part, DotProtoServiceRPCMethod)),  #330 (line in Coconut source)
                ")" + (":" if _coconut_case_comment_2 else ""),  #332 (line in Coconut source)
                *_docstring(_coconut_case_comment_2)]),]  #333 (line in Coconut source)


        raise _coconut.NotImplementedError  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    @_coconut_match_params('4 names, scope, parent, definition', {"names": '_Names', "scope": 'str', "parent": 'str', "definition": 'DotProtoDefinition', "return": 'T.List[str]'})  #288 (line in Coconut source)
    def _definitions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)
        """A definition's code, after that of everything inside of it."""  #288 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        if not _coconut_match_check_3:  #296 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("parent" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #296 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #296 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, DotProtoEnum if TYPE_CHECKING or _coconut_type(DotProtoEnum) is _coconut_type else _coconut_checkable(DotProtoEnum)):  #296 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #296 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #296 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_18[0]  #296 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[1]  #296 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_18[2]  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_3 = True  #296 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #296 (line in Coconut source)
                        _coconut_match_check_3 = None  #296 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_17, DotProtoEnum, 'DotProtoEnum', 3, ())  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #296 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #296 (line in Coconut source)
                name = _coconut_match_set_name_name  #296 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #296 (line in Coconut source)

                _coconut_where_mine_3 = _nested(parent, name)  #303 (line in Coconut source)
                _coconut_where_original_1 = identifierText(name)  #304 (line in Coconut source)
                _coconut_where_values_0 = _values(_coconut_where_mine_3, parts)  #305 (line in Coconut source)
                _coconut_where_arguments_0 = [*([f'"{_coconut_where_original_1}"',] if _coconut_where_mine_3 != _coconut_where_original_1 and not parent else []),  #307 (line in Coconut source)
                    f"""symbols={_tuple([f'"{symbol}"' for _, symbol, _ in _coconut_where_values_0])}""",  #308 (line in Coconut source)
                    f"values={_tuple([str(n) for _, _, n in _coconut_where_values_0])}"]  #309 (line in Coconut source)
                return ["\n".join([  #297 (line in Coconut source)
                    f"@protoNamed({', '.join(_coconut_where_arguments_0)})",  #298 (line in Coconut source)
                    f"union {declared(_coconut_where_mine_3)}:",  #299 (line in Coconut source)
                    *_docstring(comment),  #300 (line in Coconut source)
                    *(f"    data {con}()" for con, _, _ in _coconut_where_values_0)]),]  #301 (line in Coconut source)


        if not _coconut_match_check_3:  #311 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("names" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs) and ("parent" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #311 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #311 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, DotProtoMessage if TYPE_CHECKING or _coconut_type(DotProtoMessage) is _coconut_type else _coconut_checkable(DotProtoMessage)):  #311 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_20[0]  #311 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[1]  #311 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_20[2]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_3 = True  #311 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #311 (line in Coconut source)
                        _coconut_match_check_3 = None  #311 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_19, DotProtoMessage, 'DotProtoMessage', 3, ())  #311 (line in Coconut source)
            if _coconut_match_check_3:  #311 (line in Coconut source)
                names = _coconut_match_set_name_names  #311 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #311 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #311 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #311 (line in Coconut source)
                name = _coconut_match_set_name_name  #311 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #311 (line in Coconut source)

                _coconut_where_original_2 = identifierText(name)  #323 (line in Coconut source)
                _coconut_where_inside_1 = _Scope(names, _join(scope, _coconut_where_original_2), _nested(parent, name))  #324 (line in Coconut source)
                return [*flatten(  #313 (line in Coconut source)
                        (_definitions(names, _coconut_where_inside_1.full, _coconut_where_inside_1.mine, part.definition)  #314 (line in Coconut source)
                        for part in parts if (isinstance)(part, DotProtoMessageDefinition))), *(  #315 (line in Coconut source)
                        _one_of(_coconut_where_inside_1, part) for part in parts  #318 (line in Coconut source)
                        if (isinstance)(part, DotProtoMessageOneOf) and part.fields),  #319 (line in Coconut source)
                    _message(_coconut_where_inside_1, _coconut_where_original_2, parent, comment, parts)]  #321 (line in Coconut source)


        if not _coconut_match_check_3:  #325 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("names" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #325 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_args[0]  #325 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #325 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DotProtoService if TYPE_CHECKING or _coconut_type(DotProtoService) is _coconut_type else _coconut_checkable(DotProtoService)):  #325 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_22[0]  #325 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_22[1]  #325 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_22[2]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_3 = True  #325 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #325 (line in Coconut source)
                        _coconut_match_check_3 = None  #325 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_21, DotProtoService, 'DotProtoService', 3, ())  #325 (line in Coconut source)
            if _coconut_match_check_3:  #325 (line in Coconut source)
                names = _coconut_match_set_name_names  #325 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #325 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #325 (line in Coconut source)
                name = _coconut_match_set_name_name  #325 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #325 (line in Coconut source)

                return ["\n".join([  #326 (line in Coconut source)
                    f"data {declared(typeLikeName(identifierText(name)))}(", *(  #327 (line in Coconut source)
                        "    " + _method(_Scope(names, scope, ""), part.method)  #329 (line in Coconut source)
                        for part in parts if (isinstance)(part, DotProtoServiceRPCMethod)),  #330 (line in Coconut source)
                    ")" + (":" if comment else ""),  #332 (line in Coconut source)
                    *_docstring(comment)]),]  #333 (line in Coconut source)



        if not _coconut_match_check_3:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _definitions', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #288 (line in Coconut source)




def _tuple(items: _coconut.typing.Sequence[str]) -> str:  #337 (line in Coconut source)
    return f"({', '.join(items)}{(',' if len(items) == 1 else '')})"  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #337 (line in Coconut source)


def _docstring(comment: str) -> T.List[str]:  #340 (line in Coconut source)
    return [f"    {comment.strip()!r}",] if comment.strip() else []  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docstring)  #340 (line in Coconut source)


def _method(scope: _Scope, method: T.Any) -> str:  #344 (line in Coconut source)
    _coconut_where_name_0 = safe_name(identifierText(method.rpcMethodName))  #346 (line in Coconut source)
    _coconut_where_called_0 = lambda tp, streaming: (  #347 (line in Coconut source)
        _resolve(scope.names, scope.full, tp).name + ("$[]" if streaming else ""))  #348 (line in Coconut source)
    _coconut_where_request_0 = _coconut_where_called_0(method.rpcMethodRequestType, method.rpcMethodRequestStreaming)  #350 (line in Coconut source)
    _coconut_where_response_0 = _coconut_where_called_0(  #351 (line in Coconut source)
        method.rpcMethodResponseType, method.rpcMethodResponseStreaming)  #352 (line in Coconut source)


    return f"{declared(_coconut_where_name_0)}: {_coconut_where_request_0} -> IO[{_coconut_where_response_0}],"  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method)  #344 (line in Coconut source)


def _fields_of(part: DotProtoMessagePart) -> T.Tuple[DotProtoField, ...]:  #356 (line in Coconut source)
    _coconut_case_match_to_0 = part  #357 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #358 (line in Coconut source)
    if TYPE_CHECKING:  #358 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #358 (line in Coconut source)
        _coconut_match_set_name_field = _coconut.unmatched  #358 (line in Coconut source)
        field = _coconut.unmatched  #358 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, DotProtoMessageField if TYPE_CHECKING or _coconut_type(DotProtoMessageField) is _coconut_type else _coconut_checkable(DotProtoMessageField)):  #358 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, DotProtoMessageField, 'DotProtoMessageField', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #358 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_23[0]  #358 (line in Coconut source)
            _coconut_case_match_check_0 = True  #358 (line in Coconut source)
    if _coconut_case_match_check_0:  #358 (line in Coconut source)
        field = _coconut_match_set_name_field  #358 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #358 (line in Coconut source)
        return (field,)  #358 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #359 (line in Coconut source)
        if TYPE_CHECKING:  #359 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #359 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #359 (line in Coconut source)
            fields = _coconut.unmatched  #359 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DotProtoMessageOneOf if TYPE_CHECKING or _coconut_type(DotProtoMessageOneOf) is _coconut_type else _coconut_checkable(DotProtoMessageOneOf)):  #359 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #359 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #359 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_24[1]  #359 (line in Coconut source)
                _coconut_case_match_check_0 = True  #359 (line in Coconut source)
        if _coconut_case_match_check_0:  #359 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #359 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #359 (line in Coconut source)
            return fields  #359 (line in Coconut source)
    return ()  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #356 (line in Coconut source)


def _one_of(scope: _Scope, part: DotProtoMessageOneOf) -> str:  #363 (line in Coconut source)
    _coconut_where_mine_4 = scope.mine + typeLikeName(identifierText(part.name))  #368 (line in Coconut source)
    _coconut_where_first_0 = part.fields[0].dotProtoFieldNumber  #369 (line in Coconut source)

    def _coconut_where_option_0(numbered: (_coconut.typing.Tuple[int, DotProtoField])) -> (_coconut.typing.Tuple[str, str, str]):  #371 (line in Coconut source)
        i, field = numbered  #372 (line in Coconut source)
        original = identifierText(field.dotProtoFieldName)  #373 (line in Coconut source)
        name = safe_name(original)  #374 (line in Coconut source)
        expected = part.fields[i - 1].dotProtoFieldNumber + 1 if i else _coconut_where_first_0  #375 (line in Coconut source)
        tp = _type(scope, field.dotProtoFieldType)[0].rstrip("?")  #376 (line in Coconut source)
        return (  #377 (line in Coconut source)
            _coconut_where_mine_4 + typeLikeName(original),  #378 (line in Coconut source)
            name,  #379 (line in Coconut source)
            _annotated(tp, expected, name, field))  #380 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_option_0, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "DotProtoField": lambda: DotProtoField, "str": lambda: str})  #371 (line in Coconut source)


    return "\n".join([f"union {declared(_coconut_where_mine_4)}:", *(  #364 (line in Coconut source)
        f"    data {con}({declared(name)}: {tp})"  #365 (line in Coconut source)
        for con, name, tp in map(_coconut_where_option_0, enumerate(part.fields)))])  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #363 (line in Coconut source)


def _message(  #384 (line in Coconut source)
    scope: _Scope,  #385 (line in Coconut source)
    original: str,  #386 (line in Coconut source)
    parent: str,  #387 (line in Coconut source)
    comment: str,  #388 (line in Coconut source)
    parts: T.Tuple[DotProtoMessagePart, ...]  #389 (line in Coconut source)
    ) -> str:  #390 (line in Coconut source)
    _coconut_where_end_0 = ":" if comment.strip() else ""  #399 (line in Coconut source)
    _coconut_where_there_0 = [part for part in parts if _fields_of(part)]  #400 (line in Coconut source)
    # (the number that each part would have, after the one before it)
    _coconut_where_expected_0 = scan(  #402 (line in Coconut source)
        lambda _, part: max((x.dotProtoFieldNumber for x in _fields_of(part))) + 1, _coconut_where_there_0, 1)  #403 (line in Coconut source)
    _coconut_where_fields_0 = ["    " + _field(scope, n, part) for n, part in zip(_coconut_where_expected_0, _coconut_where_there_0)]  #407 (line in Coconut source)


    return "\n".join([  #391 (line in Coconut source)
        *([] if parent or scope.mine == original else [f'@protoNamed("{original}")',]), *(  #392 (line in Coconut source)
            [f"data {declared(scope.mine)}(", *_coconut_where_fields_0, ")" + _coconut_where_end_0] if  #394 (line in Coconut source)
            _coconut_where_fields_0 else [f"data {declared(scope.mine)}(){_coconut_where_end_0}",]),  #395 (line in Coconut source)
        *_docstring(comment)])  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #384 (line in Coconut source)


if TYPE_CHECKING:  #410 (line in Coconut source)
    def _field(scope: _Scope, expected: int, part: DotProtoMessagePart) -> str:  #410 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #412 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageOneOf):  #412 (line in Coconut source)
            oneof_name = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOneOf)(part))[0]  #412 (line in Coconut source)
            options = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOneOf)(part))[1]  #412 (line in Coconut source)
            _coconut_where_original_3 = identifierText(oneof_name)  #414 (line in Coconut source)
            _coconut_where_name_1 = safe_name(_coconut_where_original_3)  #415 (line in Coconut source)
            _coconut_where_tp_0 = f"{scope.mine}{typeLikeName(_coconut_where_original_3)}?"  #416 (line in Coconut source)
            _coconut_where_annotated_0 = _annotated(_coconut_where_tp_0, expected, _coconut_where_name_1, options[0]._replace(  #417 (line in Coconut source)
                dotProtoFieldName=oneof_name, dotProtoFieldOptions=()))  #418 (line in Coconut source)
            return f"{declared(_coconut_where_name_1)}: {_coconut_where_annotated_0} = None,"  #413 (line in Coconut source)

        (_coconut_where_field_0,) = _fields_of(part)  #422 (line in Coconut source)
        _coconut_where_name_2 = safe_name(identifierText(_coconut_where_field_0.dotProtoFieldName))  #423 (line in Coconut source)
        _coconut_where_tp_1, _coconut_where_default_0 = _type(scope, _coconut_where_field_0.dotProtoFieldType)  #424 (line in Coconut source)


        # Modules:


        return f"{declared(_coconut_where_name_2)}: {_annotated(_coconut_where_tp_1, expected, _coconut_where_name_2, _coconut_where_field_0)} = {_coconut_where_default_0},"  #421 (line in Coconut source)

else:  #410 (line in Coconut source)
    @_coconut_match_params('0 scope, expected, part', {"scope": '_Scope', "expected": 'int', "part": 'DotProtoMessagePart', "return": 'str'})  #410 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #410 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #410 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #410 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #410 (line in Coconut source)
        if not _coconut_match_check_4:  #412 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs) and ("expected" not in _coconut_match_kwargs):  #412 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #412 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_match_args[1]  #412 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DotProtoMessageOneOf if TYPE_CHECKING or _coconut_type(DotProtoMessageOneOf) is _coconut_type else _coconut_checkable(DotProtoMessageOneOf)):  #412 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #412 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_oneof_name = _coconut_match_temp_26[0]  #412 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_26[1]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_4 = True  #412 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #412 (line in Coconut source)
                        _coconut_match_check_4 = None  #412 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_25, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2, ())  #412 (line in Coconut source)
            if _coconut_match_check_4:  #412 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #412 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #412 (line in Coconut source)
                oneof_name = _coconut_match_set_name_oneof_name  #412 (line in Coconut source)
                options = _coconut_match_set_name_options  #412 (line in Coconut source)

                _coconut_where_original_3 = identifierText(oneof_name)  #414 (line in Coconut source)
                _coconut_where_name_1 = safe_name(_coconut_where_original_3)  #415 (line in Coconut source)
                _coconut_where_tp_0 = f"{scope.mine}{typeLikeName(_coconut_where_original_3)}?"  #416 (line in Coconut source)
                _coconut_where_annotated_0 = _annotated(_coconut_where_tp_0, expected, _coconut_where_name_1, options[0]._replace(  #417 (line in Coconut source)
                    dotProtoFieldName=oneof_name, dotProtoFieldOptions=()))  #418 (line in Coconut source)
                return f"{declared(_coconut_where_name_1)}: {_coconut_where_annotated_0} = None,"  #413 (line in Coconut source)


        if not _coconut_match_check_4:  #420 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("scope" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("expected" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("part" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("scope")  #420 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("expected")  #420 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("part")  #420 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_temp_27  #420 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_match_temp_28  #420 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_29  #420 (line in Coconut source)
                if not _coconut_match_kwargs:  #420 (line in Coconut source)
                    _coconut_match_check_4 = True  #420 (line in Coconut source)
            if _coconut_match_check_4:  #420 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #420 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #420 (line in Coconut source)
                part = _coconut_match_set_name_part  #420 (line in Coconut source)

                (_coconut_where_field_0,) = _fields_of(part)  #422 (line in Coconut source)
                _coconut_where_name_2 = safe_name(identifierText(_coconut_where_field_0.dotProtoFieldName))  #423 (line in Coconut source)
                _coconut_where_tp_1, _coconut_where_default_0 = _type(scope, _coconut_where_field_0.dotProtoFieldType)  #424 (line in Coconut source)





                return f"{declared(_coconut_where_name_2)}: {_annotated(_coconut_where_tp_1, expected, _coconut_where_name_2, _coconut_where_field_0)} = {_coconut_where_default_0},"  #421 (line in Coconut source)


        if not _coconut_match_check_4:  #410 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #410 (line in Coconut source)




def renderModule(names: _Names, path: str, proto: DotProto) -> str:  #430 (line in Coconut source)
    """A file's module, from what the names in it mean."""  #431 (line in Coconut source)
    _coconut_where_package_0 = _package(proto)  #436 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(  #437 (line in Coconut source)
        proto.protoDefinitions,  #438 (line in Coconut source)
        key=lambda x: (not (isinstance)(x, DotProtoEnum), (isinstance)(x, DotProtoService)))  #439 (line in Coconut source)
    _coconut_where_definitions_0 = [  #441 (line in Coconut source)
        *flatten((_definitions(names, _coconut_where_package_0, "", x) for x in _coconut_where_in_order_0)),]  #442 (line in Coconut source)
    _coconut_where_body_0 = "\n".join(_coconut_where_definitions_0)  #444 (line in Coconut source)


    return "\n\n\n".join([  #432 (line in Coconut source)
        "\n".join([f'"""Types from {path}."""', "", *_imports(names, _coconut_where_body_0)]),  #433 (line in Coconut source)
        *_coconut_where_definitions_0]) + "\n"  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderModule)  #430 (line in Coconut source)


def _imports(names: _Names, body: str) -> T.List[str]:  #447 (line in Coconut source)
    _coconut_where_is_used_0 = lambda name: _re.search(  #455 (line in Coconut source)
        fr"(?<![\w.\"]){_re.escape(name)}\b", body  #456 (line in Coconut source)
        ) is not None  #457 (line in Coconut source)
    _coconut_where_elsewhere_0 = [  #458 (line in Coconut source)
        (module, name)  #459 (line in Coconut source)
        for module, name in (  #460 (line in Coconut source)
            *_ALWAYS,  #461 (line in Coconut source)
            *((x.module, y) for x in names.values() for y in (x.name, x.first) if y))  #462 (line in Coconut source)
        if module and _coconut_where_is_used_0(name)]  #464 (line in Coconut source)
    _coconut_where_by_module_0 = collectby(_coconut.operator.itemgetter((0)), _coconut_where_elsewhere_0, value_func=_coconut.operator.itemgetter((1)))  #466 (line in Coconut source)


    return [  #448 (line in Coconut source)
        *(["import typing as T", ""] if "T." in body else []), *(  #449 (line in Coconut source)
            _import(module, sorted(frozenset(used)))  #451 (line in Coconut source)
            for module, used in sorted(_coconut_where_by_module_0.items()))]  #452 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imports)  #447 (line in Coconut source)


def _import(module: str, names: T.List[str]) -> str:  #469 (line in Coconut source)
    return f"from {module} import {', '.join(names)}" if len(names) < 5 else (  #470 (line in Coconut source)
        "\n".join([f"from {module} import (", *(f"    {name}," for name in names), ")"]))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_import)  #469 (line in Coconut source)


_ALWAYS: T.Tuple[(_coconut.typing.Tuple[str, str]), ...] = (  #475 (line in Coconut source)
    ("prelude.base.io", "IO"),  #476 (line in Coconut source)
    ("prelude.Proto3.Suite.Class", "protoNamed"),  #477 (line in Coconut source)
    *(("prelude.Proto3.Suite.Types", name) for name in (  #478 (line in Coconut source)
        "ProtoField", "Enumerated", "float32", "int32", "uint32", "uint64", "sint32",  #479 (line in Coconut source)
        "sint64", "fixed32", "fixed64", "sfixed32", "sfixed64")))  #480 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #475 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def compileDotProto(path: str, proto: DotProto) -> str:  #485 (line in Coconut source)
    """
    renderHsModuleForDotProto :: DotProto -> m String
    -- of a file that needs no others, apart from google.protobuf's. What's wrong is a
    --  CompileError
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(renderModule)({**_BUILT_IN, **_names_in("", proto)}, path, proto)  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileDotProto)  #485 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def compileDotProtoFile(args: CompileArgs) -> IO[Either[CompileError, Unit]]:  #494 (line in Coconut source)
    """
    compileDotProtoFile :: CompileArgs -> IO (Either CompileError ())
    -- only the one file, as Haskell's: each file that it imports is compiled on its own
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _compile(args))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileDotProtoFile)  #494 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def compileDotProtoFileOrDie(args: CompileArgs) -> IO[Unit]:  #502 (line in Coconut source)
    """
    compileDotProtoFileOrDie :: CompileArgs -> IO ()
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(compileDotProtoFile(args).__fmap__)(_or_raise)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileDotProtoFileOrDie)  #502 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    def _or_raise(result: Either[CompileError, Unit]) -> Unit:  #509 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #509 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #509 (line in Coconut source)
                pass  #509 (line in Coconut source)
            else:  #509 (line in Coconut source)
                _coconut.match_must_be_total(result)  #509 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #511 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #511 (line in Coconut source)
            return x  #511 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #512 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #512 (line in Coconut source)
            raise problem  #513 (line in Coconut source)


        raise _coconut.NotImplementedError  #509 (line in Coconut source)
else:  #509 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[CompileError, Unit]', "return": 'Unit'})  #509 (line in Coconut source)
    def _or_raise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        if not _coconut_match_check_5:  #511 (line in Coconut source)
            if _coconut_match_args_len == 1:  #511 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #511 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #511 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Right, 'Right', 1)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #511 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_5 = True  #511 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #511 (line in Coconut source)
                        _coconut_match_check_5 = None  #511 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_30, Right, 'Right', 1, ())  #511 (line in Coconut source)
            if _coconut_match_check_5:  #511 (line in Coconut source)
                x = _coconut_match_set_name_x  #511 (line in Coconut source)

                return x  #511 (line in Coconut source)

        if not _coconut_match_check_5:  #512 (line in Coconut source)
            if _coconut_match_args_len == 1:  #512 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #512 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Left, 'Left', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #512 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_33[0]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_5 = True  #512 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #512 (line in Coconut source)
                        _coconut_match_check_5 = None  #512 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_32, Left, 'Left', 1, ())  #512 (line in Coconut source)
            if _coconut_match_check_5:  #512 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #512 (line in Coconut source)

                raise problem  #513 (line in Coconut source)



        if not _coconut_match_check_5:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_raise', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #509 (line in Coconut source)




@_coconut_tco  #516 (line in Coconut source)
def _compile(args: CompileArgs) -> Either[CompileError, Unit]:  #516 (line in Coconut source)
    try:  #517 (line in Coconut source)
        proto = _read(args, args.inputProto)  #518 (line in Coconut source)
        names = {  #519 (line in Coconut source)
            **_BUILT_IN,  #520 (line in Coconut source)
            **_imported(args, _coconut.frozenset([args.inputProto]), proto, False),  #521 (line in Coconut source)
            **_names_in("", proto)}  #522 (line in Coconut source)
        text = renderModule(names, args.inputProto, proto)  #524 (line in Coconut source)
    except CompileError as problem:  #525 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problem)  #526 (line in Coconut source)
    parts = moduleName(args.inputProto).split(".")  #527 (line in Coconut source)
    folder = _Path(args.outputDir).joinpath(*parts[:-1])  #528 (line in Coconut source)
    folder.mkdir(parents=True, exist_ok=True)  #529 (line in Coconut source)
    (folder / f"{parts[-1]}.coco").write_text(text, encoding="utf-8")  #530 (line in Coconut source)
    return _coconut_tail_call_of(Right)(())  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compile)  #516 (line in Coconut source)


def _read(args: CompileArgs, path: str) -> DotProto:  #534 (line in Coconut source)
    files = [  #535 (line in Coconut source)
        file for x in args.includeDir for file in [_Path(x) / path,] if file.is_file()]  #536 (line in Coconut source)
    if not files:  #538 (line in Coconut source)
        raise CompileError(f"can't find {path} in {', '.join(args.includeDir)}")  #539 (line in Coconut source)
    _coconut_case_match_to_1 = parseProtoWithFile(path, files[0].read_text(encoding="utf-8"))  #540 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #541 (line in Coconut source)
    if TYPE_CHECKING:  #541 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #541 (line in Coconut source)
        _coconut_match_set_name_proto = _coconut.unmatched  #541 (line in Coconut source)
        proto = _coconut.unmatched  #541 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #541 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #541 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #541 (line in Coconut source)
            _coconut_match_set_name_proto = _coconut_match_temp_34[0]  #541 (line in Coconut source)
            _coconut_case_match_check_1 = True  #541 (line in Coconut source)
    if _coconut_case_match_check_1:  #541 (line in Coconut source)
        proto = _coconut_match_set_name_proto  #541 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #541 (line in Coconut source)
        return proto  #542 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #543 (line in Coconut source)
        if TYPE_CHECKING:  #543 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #543 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #543 (line in Coconut source)
            problem = _coconut.unmatched  #543 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #543 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #543 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #543 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_35[0]  #543 (line in Coconut source)
                _coconut_case_match_check_1 = True  #543 (line in Coconut source)
        if _coconut_case_match_check_1:  #543 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #543 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #543 (line in Coconut source)
            raise CompileError(errorBundlePretty(problem))  #544 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #540 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #540 (line in Coconut source)
                _coconut.match_already_handled()  #540 (line in Coconut source)
            else:  #540 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #540 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #540 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #534 (line in Coconut source)


def _imported(  #547 (line in Coconut source)
    args: CompileArgs,  #548 (line in Coconut source)
    seen: T.FrozenSet[str],  #549 (line in Coconut source)
    proto: DotProto,  #550 (line in Coconut source)
    only_public: bool  #551 (line in Coconut source)
    ) -> _Names:  #552 (line in Coconut source)
    """The names that a file's imports bring, and what those import publicly."""  #553 (line in Coconut source)
    @_coconut_tco  #554 (line in Coconut source)
    def _coconut_where_names_from_0(path: str) -> T.Any:  #559 (line in Coconut source)
        other = _read(args, path)  #560 (line in Coconut source)
        return _coconut_tail_call_of({  #561 (line in Coconut source)
            **_imported(args, seen | _coconut.frozenset([path]), other, True),  #562 (line in Coconut source)
            **_names_in(args.modulePrefix + moduleName(path), other)  #563 (line in Coconut source)
            }.items)()  #564 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_names_from_0, None, lambda: {"str": lambda: str, "T": lambda: T})  #559 (line in Coconut source)


    return dict(flatten((_coconut_where_names_from_0(x.dotProtoImportPath) for x in proto.protoImports if (  #554 (line in Coconut source)
        x.dotProtoImportPath not in seen  #555 (line in Coconut source)
        and not x.dotProtoImportPath.startswith("google/protobuf/")  #556 (line in Coconut source)
        and (x.dotProtoImportQualifier == "public" or not only_public)))))  #557 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imported)  #547 (line in Coconut source)


__all__ = [  #567 (line in Coconut source)
    "CompileArgs",  #568 (line in Coconut source)
    "CompileError",  #569 (line in Coconut source)
    "moduleName",  #570 (line in Coconut source)
    "typeLikeName",  #571 (line in Coconut source)
    "renderModule",  #572 (line in Coconut source)
    "compileDotProto",  #573 (line in Coconut source)
    "compileDotProtoFile",  #574 (line in Coconut source)
    "compileDotProtoFileOrDie"]  #575 (line in Coconut source)
