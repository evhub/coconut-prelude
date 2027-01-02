#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x288341c7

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
streams are iterables; and for clients and servers of gRPC (Network.GRPC), each of its
procedures is a value too, such as Shop_Buy for the service Shop's Buy.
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



from pathlib import Path as _Path  #36 (line in Coconut source)
from pathlib import PurePosixPath as _PurePosixPath  #36 (line in Coconut source)
import re as _re  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    import typing as T  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    try:  #38 (line in Coconut source)
        T = _coconut.typing  #38 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #38 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #38 (line in Coconut source)

from prelude.base.io import IO  #40 (line in Coconut source)
from prelude.base.source import declared  #41 (line in Coconut source)
from prelude.base.source import safe_name  #41 (line in Coconut source)
from prelude.base.types import Either  #42 (line in Coconut source)
from prelude.base.types import Left  #42 (line in Coconut source)
from prelude.base.types import Right  #42 (line in Coconut source)
from prelude.base.types import Unit  #42 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import BoolLit  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProto  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoDefinition  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnum  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoEnumField  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoField  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoIdentifier  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessage  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageDefinition  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageField  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessageOneOf  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoMessagePart  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoOption  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoPrimType  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoService  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoServiceRPCMethod  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoType  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Map  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Named  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Optional  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Prim  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Repeated  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import StringLit  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import identifierText  #43 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Parsing import parseProtoWithFile  #69 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.Rendering import renderType  #70 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #71 (line in Coconut source)


class CompileArgs(_coconut.NamedTuple("CompileArgs", [("includeDir", 'T.List[str]'), ("inputProto", 'str'), ("outputDir", 'str'), ("modulePrefix", 'str')])):  #74 (line in Coconut source)
    """
    data CompileArgs
    -- where .proto files are looked for, which one to compile, and where its module
    --  goes. Modules import each other as modulePrefix + "Shop.Order"
    """  #84 (line in Coconut source)


    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('includeDir', 'inputProto', 'outputDir', 'modulePrefix')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        includeDir: T.List[str]  #74 (line in Coconut source)
        inputProto: str  #74 (line in Coconut source)
        outputDir: str  #74 (line in Coconut source)
        modulePrefix: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (includeDir, inputProto, outputDir, modulePrefix,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    def __new__(cls,  #74 (line in Coconut source)
        includeDir: T.List[str],  #75 (line in Coconut source)
        inputProto: str,  #76 (line in Coconut source)
        outputDir: str,  #77 (line in Coconut source)
        modulePrefix: str=""):  #78 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (includeDir, inputProto, outputDir, modulePrefix))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #74 (line in Coconut source)
        _field_defaults = {"modulePrefix": __new__.__defaults__[0]}  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('includeDir', 'inputProto', 'outputDir', 'modulePrefix'))  #74 (line in Coconut source)

class CompileError(Exception):  #87 (line in Coconut source)
    """
    data CompileError
    """  #90 (line in Coconut source)


# Names:


def moduleName(path: str) -> str:  #96 (line in Coconut source)
    """A file's module: Shop.OrderItem for shop/order_item.proto."""  #97 (line in Coconut source)
    return ".".join(map(typeLikeName, _PurePosixPath(path).with_suffix("").parts))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moduleName)  #96 (line in Coconut source)


def typeLikeName(name: str) -> str:  #101 (line in Coconut source)
    """
    typeLikeName :: String -> String
    -- as FooBar, for foo_bar
    """  #105 (line in Coconut source)
    return "".join([part[:1].upper() + part[1:] for part in _re.split("[^a-zA-Z0-9]+", name)])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeLikeName)  #101 (line in Coconut source)


class _Entry(_coconut.NamedTuple("_Entry", [("name", 'str'), ("module", 'str'), ("first", '_coconut.typing.Optional[str]')])):  #109 (line in Coconut source)
    """
    What a message or an enum is called, in which module (none for the one that's
    being written), and an enum's first value.
    """  #113 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('name', 'module', 'first')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        name: str  #109 (line in Coconut source)
        module: str  #109 (line in Coconut source)
        first: _coconut.typing.Optional[str]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, module, first,) = _coconut.data_field_getters(3)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'module', 'first'))  #109 (line in Coconut source)

if TYPE_CHECKING:  #116 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.Mapping[str, _Entry]')  # type: _coconut.typing.TypeAlias  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.Mapping[str, _Entry]', _coconut.globals())  #116 (line in Coconut source)



_BUILT_IN: _Names = {  #119 (line in Coconut source)
    f"google.protobuf.{name}": _Entry(as_, module, None)  #120 (line in Coconut source)
    for module, names in ((  #121 (line in Coconut source)
            "prelude.Data.Time.Clock",  #123 (line in Coconut source)
            (("Timestamp", "UTCTime"), ("Duration", "NominalDiffTime"))),  #124 (line in Coconut source)
        ("prelude.Proto3.Suite.Types", tuple(((x, x) for x in (  #126 (line in Coconut source)
            "DoubleValue", "FloatValue", "Int64Value", "UInt64Value", "Int32Value",  #127 (line in Coconut source)
            "UInt32Value", "BoolValue", "StringValue", "BytesValue", "Empty", "Any")))))  #128 (line in Coconut source)
    for name, as_ in names}  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _package(proto: DotProto) -> str:  #135 (line in Coconut source)
    if proto.protoPackage is None:  #136 (line in Coconut source)
        return ""  #136 (line in Coconut source)
    return _coconut_tail_call_of(identifierText)(proto.protoPackage)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_package)  #135 (line in Coconut source)


def _join(*parts: str) -> str:  #139 (line in Coconut source)
    return ".".join([part for part in parts if part])  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_join)  #139 (line in Coconut source)


def _names_in(module: str, proto: DotProto) -> _Names:  #142 (line in Coconut source)
    return dict(  #143 (line in Coconut source)
        flatten((_entries(module, _package(proto), "", x) for x in proto.protoDefinitions)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_in)  #142 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    def _entries(module: str, scope: str, parent: str, definition: DotProtoDefinition) -> T.List[(_coconut.typing.Tuple[str, _Entry])]:  #148 (line in Coconut source)
        """The full names of a definition and of what's inside."""  #148 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #148 (line in Coconut source)
            if _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoEnum, 3)[0] or DotProtoEnum) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoMessage, 3)[0] or DotProtoMessage) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoService, 3)[0] or DotProtoService):  #148 (line in Coconut source)
                pass  #148 (line in Coconut source)
            else:  #148 (line in Coconut source)
                _coconut.match_must_be_total(definition)  #148 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoEnum):  #156 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[1]  #156 (line in Coconut source)
            _coconut_case_parts_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[2]  #156 (line in Coconut source)
            _coconut_where_mine_0 = _nested(parent, _coconut_case_name_0)  #163 (line in Coconut source)
            return [(  #157 (line in Coconut source)
                    _join(scope, identifierText(_coconut_case_name_0)),  #159 (line in Coconut source)
                    _Entry(_coconut_where_mine_0, module, _values(_coconut_where_mine_0, _coconut_case_parts_0)[0][0])),]  #160 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoMessage):  #164 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[1]  #164 (line in Coconut source)
            _coconut_case_parts_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[2]  #164 (line in Coconut source)
            _coconut_where_inside_0 = _join(scope, identifierText(_coconut_case_name_1))  #172 (line in Coconut source)
            _coconut_where_mine_1 = _nested(parent, _coconut_case_name_1)  #173 (line in Coconut source)
            return [  #165 (line in Coconut source)
                (_coconut_where_inside_0, _Entry(_coconut_where_mine_1, module, None)),  #166 (line in Coconut source)
                *flatten(  #167 (line in Coconut source)
                    (_entries(module, _coconut_where_inside_0, _coconut_where_mine_1, x.definition)  #168 (line in Coconut source)
                    for x in _coconut_case_parts_1 if (isinstance)(x, DotProtoMessageDefinition)))]  #169 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoService):  #174 (line in Coconut source)
            return []  #174 (line in Coconut source)


        raise _coconut.NotImplementedError  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_match_params('4 module, scope, parent, definition', {"module": 'str', "scope": 'str', "parent": 'str', "definition": 'DotProtoDefinition', "return": 'T.List[(_coconut.typing.Tuple[str, _Entry])]'})  #148 (line in Coconut source)
    def _entries(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """The full names of a definition and of what's inside."""  #148 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_0:  #156 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("module" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs) and ("parent" not in _coconut_match_kwargs):  #156 (line in Coconut source)
                _coconut_match_set_name_module = _coconut_match_args[0]  #156 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #156 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #156 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DotProtoEnum if TYPE_CHECKING or _coconut_type(DotProtoEnum) is _coconut_type else _coconut_checkable(DotProtoEnum)):  #156 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[1]  #156 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_1[2]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #156 (line in Coconut source)
                        _coconut_match_check_0 = None  #156 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, DotProtoEnum, 'DotProtoEnum', 3, ())  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                module = _coconut_match_set_name_module  #156 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #156 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #156 (line in Coconut source)
                name = _coconut_match_set_name_name  #156 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #156 (line in Coconut source)

                _coconut_where_mine_0 = _nested(parent, name)  #163 (line in Coconut source)
                return [(_join(scope, identifierText(name)),  #159 (line in Coconut source)
                        _Entry(_coconut_where_mine_0, module, _values(_coconut_where_mine_0, parts)[0][0])),]  #160 (line in Coconut source)


        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("module" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs) and ("parent" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_module = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #164 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #164 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, DotProtoMessage if TYPE_CHECKING or _coconut_type(DotProtoMessage) is _coconut_type else _coconut_checkable(DotProtoMessage)):  #164 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[1]  #164 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_3[2]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #164 (line in Coconut source)
                        _coconut_match_check_0 = None  #164 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, DotProtoMessage, 'DotProtoMessage', 3, ())  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                module = _coconut_match_set_name_module  #164 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #164 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #164 (line in Coconut source)
                name = _coconut_match_set_name_name  #164 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #164 (line in Coconut source)

                _coconut_where_inside_0 = _join(scope, identifierText(name))  #172 (line in Coconut source)
                _coconut_where_mine_1 = _nested(parent, name)  #173 (line in Coconut source)
                return [(_coconut_where_inside_0, _Entry(_coconut_where_mine_1, module, None)),  #166 (line in Coconut source)
                    *flatten(  #167 (line in Coconut source)
                        (_entries(module, _coconut_where_inside_0, _coconut_where_mine_1, x.definition)  #168 (line in Coconut source)
                        for x in parts if (isinstance)(x, DotProtoMessageDefinition)))]  #169 (line in Coconut source)


        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 4:  #174 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, DotProtoService if TYPE_CHECKING or _coconut_type(DotProtoService) is _coconut_type else _coconut_checkable(DotProtoService)):  #174 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #174 (line in Coconut source)
                        _coconut_match_check_0 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, DotProtoService, 'DotProtoService', 3, ())  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)

                return []  #174 (line in Coconut source)



        if not _coconut_match_check_0:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _entries', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #148 (line in Coconut source)




def _nested(parent: str, name: DotProtoIdentifier) -> str:  #177 (line in Coconut source)
    """
    nestedTypeName :: DotProtoIdentifier -> String -> m String
    """  #180 (line in Coconut source)
    _coconut_where_mine_2 = typeLikeName(identifierText(name))  #182 (line in Coconut source)


    return f"{parent}_{_coconut_where_mine_2}" if parent else _coconut_where_mine_2  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #177 (line in Coconut source)


def _values(enum: str, parts: _coconut.typing.Iterable[T.Any]) -> T.List[(_coconut.typing.Tuple[str, str, int])]:  #185 (line in Coconut source)
    """An enum's constructors, symbols, and numbers."""  #186 (line in Coconut source)
    found = [  #187 (line in Coconut source)
        (enum + symbol, symbol, part.value)  #188 (line in Coconut source)
        for part in parts if (isinstance)(part, DotProtoEnumField)  #189 (line in Coconut source)
        for symbol in [identifierText(part.name),]]  #190 (line in Coconut source)
    if not found or found[0][2] != 0:  #192 (line in Coconut source)
        raise CompileError(f"{enum}'s first value has to be there, and to be 0")  #193 (line in Coconut source)
    return found  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #185 (line in Coconut source)


def _resolve(names: _Names, scope: str, name: DotProtoIdentifier) -> _Entry:  #197 (line in Coconut source)
    """What a name means, which is looked for from the inside to the outside."""  #198 (line in Coconut source)
    text = identifierText(name)  #199 (line in Coconut source)
    parts = scope.split(".")  #200 (line in Coconut source)
    candidates = [text[1:],] if text.startswith(".") else [  #201 (line in Coconut source)
        _join(*parts[:n], text) for n in range(len(parts), -1, -1)]  #202 (line in Coconut source)
    found = [names[x] for x in candidates if x in names]  #204 (line in Coconut source)
    if not found:  #205 (line in Coconut source)
        raise CompileError(f"there's no {text} in {scope or 'the file'}")  #206 (line in Coconut source)
    return found[0]  #207 (line in Coconut source)


# Types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #197 (line in Coconut source)


_PRIMITIVES: T.Dict[str, (_coconut.typing.Tuple[str, str])] = {  #213 (line in Coconut source)
    "int64": ("int", "0"), "double": ("float", "0.0"), "float": ("float32", "0.0"),  #214 (line in Coconut source)
    "bool": ("bool", "False"), "string": ("str", '""'), "bytes": ("bytes", 'b""')}  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


class _Scope(_coconut.NamedTuple("_Scope", [("names", '_Names'), ("full", 'str'), ("mine", 'str')])):  #219 (line in Coconut source)
    """What can be used, and where: a message's full name, and the name of its type."""  #220 (line in Coconut source)


    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('names', 'full', 'mine')  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        names: _Names  #219 (line in Coconut source)
        full: str  #219 (line in Coconut source)
        mine: str  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, full, mine,) = _coconut.data_field_getters(3)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'full', 'mine'))  #219 (line in Coconut source)

if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def _prim(scope: _Scope, tp: DotProtoPrimType) -> (_coconut.typing.Tuple[str, str]):  #223 (line in Coconut source)
        """What a value's type is called, and what its default is."""  #223 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Named, 'Named', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        if _coconut.isinstance(tp, Named):  #226 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Named)(tp))[0]  #226 (line in Coconut source)
            _coconut_where_entry_0 = _resolve(scope.names, scope.full, name)  #231 (line in Coconut source)
            return ((_coconut_where_entry_0.name, "None") if _is_wrapper(_coconut_where_entry_0)  #227 (line in Coconut source)
                else (f"{_coconut_where_entry_0.name}?", "None") if _coconut_where_entry_0.first is None  #228 (line in Coconut source)
                else (f"Enumerated[{_coconut_where_entry_0.name}]", f"{_coconut_where_entry_0.first}()"))  #229 (line in Coconut source)

        return _PRIMITIVES.get(renderType(tp), (renderType(tp), "0"))  #232 (line in Coconut source)


else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('0 scope, tp', {"scope": '_Scope', "tp": 'DotProtoPrimType', "return": '(_coconut.typing.Tuple[str, str])'})  #223 (line in Coconut source)
    def _prim(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """What a value's type is called, and what its default is."""  #223 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        if not _coconut_match_check_1:  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Named if TYPE_CHECKING or _coconut_type(Named) is _coconut_type else _coconut_checkable(Named)):  #226 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Named, 'Named', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_1 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #226 (line in Coconut source)
                        _coconut_match_check_1 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Named, 'Named', 1, ())  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #226 (line in Coconut source)
                name = _coconut_match_set_name_name  #226 (line in Coconut source)

                _coconut_where_entry_0 = _resolve(scope.names, scope.full, name)  #231 (line in Coconut source)
                return ((_coconut_where_entry_0.name, "None") if _is_wrapper(_coconut_where_entry_0)  #227 (line in Coconut source)
                    else (f"{_coconut_where_entry_0.name}?", "None") if _coconut_where_entry_0.first is None  #228 (line in Coconut source)
                    else (f"Enumerated[{_coconut_where_entry_0.name}]", f"{_coconut_where_entry_0.first}()"))  #229 (line in Coconut source)


        if not _coconut_match_check_1:  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #232 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_1 = True  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #232 (line in Coconut source)

                return _coconut_tail_call_of(_PRIMITIVES.get)(renderType(tp), (renderType(tp), "0"))  #232 (line in Coconut source)



        if not _coconut_match_check_1:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prim', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #223 (line in Coconut source)




@_coconut_tco  #235 (line in Coconut source)
def _is_wrapper(entry: _Entry) -> bool:  #235 (line in Coconut source)
    """Whether it's one of google.protobuf's types that can be None already."""  #236 (line in Coconut source)
    if TYPE_CHECKING:  #237 (line in Coconut source)
        return entry.module == "prelude.Proto3.Suite.Types" and entry.name.endswith("Value")  #237 (line in Coconut source)
    else:  #237 (line in Coconut source)
        _coconut_tail_operand_0 = entry.module == "prelude.Proto3.Suite.Types"  #237 (line in Coconut source)
        if not _coconut_tail_operand_0:  #237 (line in Coconut source)
            return _coconut_tail_operand_0  #237 (line in Coconut source)
        return _coconut_tail_call_of(entry.name.endswith)("Value")  #237 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_wrapper)  #235 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _bare(scope: _Scope, tp: DotProtoPrimType) -> str:  #240 (line in Coconut source)
    return _coconut_tail_call_of(_prim(scope, tp)[0].rstrip)("?")  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bare)  #240 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def _type(scope: _Scope, tp: DotProtoType) -> (_coconut.typing.Tuple[str, str]):  #243 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #243 (line in Coconut source)
            if _coconut.isinstance(tp, _coconut.unhandled_data_type(Prim, 1)[0] or Prim) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Optional, 1)[0] or Optional) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Repeated, 1)[0] or Repeated) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Map, 2)[0] or Map):  #243 (line in Coconut source)
                pass  #243 (line in Coconut source)
            else:  #243 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #243 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Repeated, 'Repeated', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Map, 'Map', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        if _coconut.isinstance(tp, Prim):  #245 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prim)(tp))[0]  #245 (line in Coconut source)
            return _prim(scope, _coconut_case_tp_0)  #245 (line in Coconut source)
        if _coconut.isinstance(tp, Optional):  #246 (line in Coconut source)
            _coconut_case_tp_1 = _coconut.data_fields_tuple(_coconut.fields_of(Optional)(tp))[0]  #246 (line in Coconut source)
            return (_bare(scope, _coconut_case_tp_1) + "?", "None")  #246 (line in Coconut source)
        if _coconut.isinstance(tp, Repeated):  #247 (line in Coconut source)
            _coconut_case_tp_2 = _coconut.data_fields_tuple(_coconut.fields_of(Repeated)(tp))[0]  #247 (line in Coconut source)
            return (_bare(scope, _coconut_case_tp_2) + "[]", "[]")  #247 (line in Coconut source)
        if _coconut.isinstance(tp, Map):  #248 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(Map)(tp))[0]  #248 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Map)(tp))[1]  #248 (line in Coconut source)
            return (f"T.Mapping[{_bare(scope, key)}, {_bare(scope, value)}]", "frozendict()")  #249 (line in Coconut source)


        raise _coconut.NotImplementedError  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('2 scope, tp', {"scope": '_Scope', "tp": 'DotProtoType', "return": '(_coconut.typing.Tuple[str, str])'})  #243 (line in Coconut source)
    def _type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        if not _coconut_match_check_2:  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #245 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Prim if TYPE_CHECKING or _coconut_type(Prim) is _coconut_type else _coconut_checkable(Prim)):  #245 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_10[0]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_2 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #245 (line in Coconut source)
                        _coconut_match_check_2 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, Prim, 'Prim', 1, ())  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #245 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #245 (line in Coconut source)

                return _coconut_tail_call_of(_prim)(scope, tp)  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #246 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Optional if TYPE_CHECKING or _coconut_type(Optional) is _coconut_type else _coconut_checkable(Optional)):  #246 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_12[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #246 (line in Coconut source)
                        _coconut_match_check_2 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Optional, 'Optional', 1, ())  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #246 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #246 (line in Coconut source)

                return (_bare(scope, tp) + "?", "None")  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #247 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #247 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Repeated if TYPE_CHECKING or _coconut_type(Repeated) is _coconut_type else _coconut_checkable(Repeated)):  #247 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Repeated, 'Repeated', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #247 (line in Coconut source)
                        _coconut_match_check_2 = None  #247 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Repeated, 'Repeated', 1, ())  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #247 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #247 (line in Coconut source)

                return (_bare(scope, tp) + "[]", "[]")  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("scope" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #248 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Map, 'Map', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_16[0]  #248 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_16[1]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_2 = True  #248 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #248 (line in Coconut source)
                        _coconut_match_check_2 = None  #248 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_15, Map, 'Map', 2, ())  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #248 (line in Coconut source)
                key = _coconut_match_set_name_key  #248 (line in Coconut source)
                value = _coconut_match_set_name_value  #248 (line in Coconut source)

                return (f"T.Mapping[{_bare(scope, key)}, {_bare(scope, value)}]", "frozendict()")  #249 (line in Coconut source)



        if not _coconut_match_check_2:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #243 (line in Coconut source)




def _annotated(  #252 (line in Coconut source)
    tp: str,  #253 (line in Coconut source)
    number: _coconut.typing.Optional[int],  #254 (line in Coconut source)
    name: str,  #255 (line in Coconut source)
    field: DotProtoField  #256 (line in Coconut source)
    ) -> str:  #257 (line in Coconut source)
    """A type, with what it doesn't say about its field."""  #258 (line in Coconut source)
    _coconut_where_original_0 = identifierText(field.dotProtoFieldName)  #260 (line in Coconut source)
    _coconut_where_infos_0 = [*([]  #261 (line in Coconut source)
            if number == field.dotProtoFieldNumber  #264 (line in Coconut source)
            else [str(field.dotProtoFieldNumber),]),  #265 (line in Coconut source)
        *([] if name == _coconut_where_original_0 else [f"name={_coconut_where_original_0!r}",]), *(  #267 (line in Coconut source)
            f"jsonName={option.dotProtoOptionValue.string!r}"  #269 (line in Coconut source)
            for option in field.dotProtoFieldOptions  #270 (line in Coconut source)
            if _is_option("json_name", option)  #271 (line in Coconut source)
            and (isinstance)(option.dotProtoOptionValue, StringLit)), *(  #272 (line in Coconut source)
            "packed=False" for option in field.dotProtoFieldOptions  #275 (line in Coconut source)
            if _is_option("packed", option)  #276 (line in Coconut source)
            and option.dotProtoOptionValue == BoolLit(False))]  #277 (line in Coconut source)


    return f"T.Annotated[{tp}, ProtoField({', '.join(_coconut_where_infos_0)})]" if _coconut_where_infos_0 else tp  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotated)  #252 (line in Coconut source)


def _is_option(name: str, option: DotProtoOption) -> bool:  #282 (line in Coconut source)
    return identifierText(option.dotProtoOptionIdentifier) == name  #283 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_option)  #282 (line in Coconut source)


if TYPE_CHECKING:  #289 (line in Coconut source)
    def _definitions(names: _Names, scope: str, parent: str, definition: DotProtoDefinition) -> T.List[str]:  #289 (line in Coconut source)
        """A definition's code, after that of everything inside of it."""  #289 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #289 (line in Coconut source)
            if _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoEnum, 3)[0] or DotProtoEnum) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoMessage, 3)[0] or DotProtoMessage) or _coconut.isinstance(definition, _coconut.unhandled_data_type(DotProtoService, 3)[0] or DotProtoService):  #289 (line in Coconut source)
                pass  #289 (line in Coconut source)
            else:  #289 (line in Coconut source)
                _coconut.match_must_be_total(definition)  #289 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        if _coconut.isinstance(definition, DotProtoEnum):  #297 (line in Coconut source)
            _coconut_case_comment_0 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[0]  #297 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[1]  #297 (line in Coconut source)
            _coconut_case_parts_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoEnum)(definition))[2]  #297 (line in Coconut source)
            _coconut_where_mine_3 = _nested(parent, _coconut_case_name_2)  #304 (line in Coconut source)
            _coconut_where_original_1 = identifierText(_coconut_case_name_2)  #305 (line in Coconut source)
            _coconut_where_values_0 = _values(_coconut_where_mine_3, _coconut_case_parts_2)  #306 (line in Coconut source)
            _coconut_where_arguments_0 = [  #307 (line in Coconut source)
                *([f'"{_coconut_where_original_1}"',] if _coconut_where_mine_3 != _coconut_where_original_1 and not parent else []),  #308 (line in Coconut source)
                f"""symbols={_tuple([f'"{symbol}"' for _, symbol, _ in _coconut_where_values_0])}""",  #309 (line in Coconut source)
                f"values={_tuple([str(n) for _, _, n in _coconut_where_values_0])}"]  #310 (line in Coconut source)
            return ["\n".join([  #298 (line in Coconut source)
                f"@protoNamed({', '.join(_coconut_where_arguments_0)})",  #299 (line in Coconut source)
                f"union {declared(_coconut_where_mine_3)}:",  #300 (line in Coconut source)
                *_docstring(_coconut_case_comment_0),  #301 (line in Coconut source)
                *(f"    data {con}()" for con, _, _ in _coconut_where_values_0)]),]  #302 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoMessage):  #312 (line in Coconut source)
            _coconut_case_comment_1 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[0]  #312 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[1]  #312 (line in Coconut source)
            _coconut_case_parts_3 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessage)(definition))[2]  #312 (line in Coconut source)
            _coconut_where_original_2 = identifierText(_coconut_case_name_3)  #324 (line in Coconut source)
            _coconut_where_inside_1 = _Scope(names, _join(scope, _coconut_where_original_2), _nested(parent, _coconut_case_name_3))  #325 (line in Coconut source)
            return [  #313 (line in Coconut source)
                *flatten(  #314 (line in Coconut source)
                    (_definitions(names, _coconut_where_inside_1.full, _coconut_where_inside_1.mine, part.definition)  #315 (line in Coconut source)
                    for part in _coconut_case_parts_3 if (isinstance)(part, DotProtoMessageDefinition))), *(  #316 (line in Coconut source)
                    _one_of(_coconut_where_inside_1, part) for part in _coconut_case_parts_3 if  #319 (line in Coconut source)
                    (isinstance)(part, DotProtoMessageOneOf) and part.fields),  #320 (line in Coconut source)
                _message(_coconut_where_inside_1, _coconut_where_original_2, parent, _coconut_case_comment_1, _coconut_case_parts_3)]  #322 (line in Coconut source)

        if _coconut.isinstance(definition, DotProtoService):  #326 (line in Coconut source)
            _coconut_case_comment_2 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[0]  #326 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[1]  #326 (line in Coconut source)
            _coconut_case_parts_4 = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoService)(definition))[2]  #326 (line in Coconut source)
            return ["\n".join([  #327 (line in Coconut source)
                f"data {declared(typeLikeName(identifierText(_coconut_case_name_4)))}(", *(  #328 (line in Coconut source)
                    "    " + _method(_Scope(names, scope, ""), part.method)  #330 (line in Coconut source)
                    for part in _coconut_case_parts_4 if (isinstance)(part, DotProtoServiceRPCMethod)),  #331 (line in Coconut source)
                ")" + (":" if _coconut_case_comment_2 else ""),  #333 (line in Coconut source)
                *_docstring(_coconut_case_comment_2)])  #334 (line in Coconut source)
                , *(["\n".join([  #335 (line in Coconut source)
                _procedure(_Scope(names, scope, ""), identifierText(_coconut_case_name_4), part.method)  #336 (line in Coconut source)
                for part in _coconut_case_parts_4 if (isinstance)(part, DotProtoServiceRPCMethod)]),  #337 (line in Coconut source)
                ] if any([(isinstance)(part, DotProtoServiceRPCMethod) for part in _coconut_case_parts_4]) else [])]  #338 (line in Coconut source)


        raise _coconut.NotImplementedError  #289 (line in Coconut source)
else:  #289 (line in Coconut source)
    @_coconut_match_params('4 names, scope, parent, definition', {"names": '_Names', "scope": 'str', "parent": 'str', "definition": 'DotProtoDefinition', "return": 'T.List[str]'})  #289 (line in Coconut source)
    def _definitions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)
        """A definition's code, after that of everything inside of it."""  #289 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #289 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #289 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
        if not _coconut_match_check_3:  #297 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("parent" not in _coconut_match_kwargs):  #297 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #297 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, DotProtoEnum if TYPE_CHECKING or _coconut_type(DotProtoEnum) is _coconut_type else _coconut_checkable(DotProtoEnum)):  #297 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, DotProtoEnum, 'DotProtoEnum', 3)  # type: _coconut_matched_fields  #297 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #297 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_18[0]  #297 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[1]  #297 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_18[2]  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_3 = True  #297 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #297 (line in Coconut source)
                        _coconut_match_check_3 = None  #297 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_17, DotProtoEnum, 'DotProtoEnum', 3, ())  #297 (line in Coconut source)
            if _coconut_match_check_3:  #297 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #297 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #297 (line in Coconut source)
                name = _coconut_match_set_name_name  #297 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #297 (line in Coconut source)

                _coconut_where_mine_3 = _nested(parent, name)  #304 (line in Coconut source)
                _coconut_where_original_1 = identifierText(name)  #305 (line in Coconut source)
                _coconut_where_values_0 = _values(_coconut_where_mine_3, parts)  #306 (line in Coconut source)
                _coconut_where_arguments_0 = [*([f'"{_coconut_where_original_1}"',] if _coconut_where_mine_3 != _coconut_where_original_1 and not parent else []),  #308 (line in Coconut source)
                    f"""symbols={_tuple([f'"{symbol}"' for _, symbol, _ in _coconut_where_values_0])}""",  #309 (line in Coconut source)
                    f"values={_tuple([str(n) for _, _, n in _coconut_where_values_0])}"]  #310 (line in Coconut source)
                return ["\n".join([  #298 (line in Coconut source)
                    f"@protoNamed({', '.join(_coconut_where_arguments_0)})",  #299 (line in Coconut source)
                    f"union {declared(_coconut_where_mine_3)}:",  #300 (line in Coconut source)
                    *_docstring(comment),  #301 (line in Coconut source)
                    *(f"    data {con}()" for con, _, _ in _coconut_where_values_0)]),]  #302 (line in Coconut source)


        if not _coconut_match_check_3:  #312 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("names" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs) and ("parent" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #312 (line in Coconut source)
                _coconut_match_set_name_parent = _coconut_match_args[2]  #312 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, DotProtoMessage if TYPE_CHECKING or _coconut_type(DotProtoMessage) is _coconut_type else _coconut_checkable(DotProtoMessage)):  #312 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, DotProtoMessage, 'DotProtoMessage', 3)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #312 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_20[0]  #312 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[1]  #312 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_20[2]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_3 = True  #312 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #312 (line in Coconut source)
                        _coconut_match_check_3 = None  #312 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_19, DotProtoMessage, 'DotProtoMessage', 3, ())  #312 (line in Coconut source)
            if _coconut_match_check_3:  #312 (line in Coconut source)
                names = _coconut_match_set_name_names  #312 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #312 (line in Coconut source)
                parent = _coconut_match_set_name_parent  #312 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #312 (line in Coconut source)
                name = _coconut_match_set_name_name  #312 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #312 (line in Coconut source)

                _coconut_where_original_2 = identifierText(name)  #324 (line in Coconut source)
                _coconut_where_inside_1 = _Scope(names, _join(scope, _coconut_where_original_2), _nested(parent, name))  #325 (line in Coconut source)
                return [*flatten(  #314 (line in Coconut source)
                        (_definitions(names, _coconut_where_inside_1.full, _coconut_where_inside_1.mine, part.definition)  #315 (line in Coconut source)
                        for part in parts if (isinstance)(part, DotProtoMessageDefinition))), *(  #316 (line in Coconut source)
                        _one_of(_coconut_where_inside_1, part) for part in parts  #319 (line in Coconut source)
                        if (isinstance)(part, DotProtoMessageOneOf) and part.fields),  #320 (line in Coconut source)
                    _message(_coconut_where_inside_1, _coconut_where_original_2, parent, comment, parts)]  #322 (line in Coconut source)


        if not _coconut_match_check_3:  #326 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("names" not in _coconut_match_kwargs) and ("scope" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[1]  #326 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DotProtoService if TYPE_CHECKING or _coconut_type(DotProtoService) is _coconut_type else _coconut_checkable(DotProtoService)):  #326 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, DotProtoService, 'DotProtoService', 3)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_22[0]  #326 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_22[1]  #326 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_22[2]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_3 = True  #326 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #326 (line in Coconut source)
                        _coconut_match_check_3 = None  #326 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_21, DotProtoService, 'DotProtoService', 3, ())  #326 (line in Coconut source)
            if _coconut_match_check_3:  #326 (line in Coconut source)
                names = _coconut_match_set_name_names  #326 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #326 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #326 (line in Coconut source)
                name = _coconut_match_set_name_name  #326 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #326 (line in Coconut source)

                return ["\n".join([  #327 (line in Coconut source)
                    f"data {declared(typeLikeName(identifierText(name)))}(", *(  #328 (line in Coconut source)
                        "    " + _method(_Scope(names, scope, ""), part.method)  #330 (line in Coconut source)
                        for part in parts if (isinstance)(part, DotProtoServiceRPCMethod)),  #331 (line in Coconut source)
                    ")" + (":" if comment else ""),  #333 (line in Coconut source)
                    *_docstring(comment)]),  #334 (line in Coconut source)
                    *(["\n".join([  #335 (line in Coconut source)
                    _procedure(_Scope(names, scope, ""), identifierText(name), part.method)  #336 (line in Coconut source)
                    for part in parts if (isinstance)(part, DotProtoServiceRPCMethod)]),  #337 (line in Coconut source)
                    ] if any([(isinstance)(part, DotProtoServiceRPCMethod) for part in parts]) else [])]  #338 (line in Coconut source)



        if not _coconut_match_check_3:  #289 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _definitions', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #289 (line in Coconut source)




def _tuple(items: _coconut.typing.Sequence[str]) -> str:  #341 (line in Coconut source)
    return f"({', '.join(items)}{(',' if len(items) == 1 else '')})"  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #341 (line in Coconut source)


def _docstring(comment: str) -> T.List[str]:  #344 (line in Coconut source)
    return [f"    {comment.strip()!r}",] if comment.strip() else []  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docstring)  #344 (line in Coconut source)


def _method(scope: _Scope, method: T.Any) -> str:  #348 (line in Coconut source)
    _coconut_where_name_0 = safe_name(identifierText(method.rpcMethodName))  #350 (line in Coconut source)
    _coconut_where_called_0 = lambda tp, streaming: (  #351 (line in Coconut source)
        _resolve(scope.names, scope.full, tp).name + ("$[]" if streaming else ""))  #352 (line in Coconut source)
    _coconut_where_request_0 = _coconut_where_called_0(method.rpcMethodRequestType, method.rpcMethodRequestStreaming)  #354 (line in Coconut source)
    _coconut_where_response_0 = _coconut_where_called_0(  #355 (line in Coconut source)
        method.rpcMethodResponseType, method.rpcMethodResponseStreaming)  #356 (line in Coconut source)


    return f"{declared(_coconut_where_name_0)}: {_coconut_where_request_0} -> IO[{_coconut_where_response_0}],"  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method)  #348 (line in Coconut source)


_STREAMING = {  #360 (line in Coconut source)
    (False, False): "NonStreaming",  #361 (line in Coconut source)
    (True, False): "ClientStreaming",  #362 (line in Coconut source)
    (False, True): "ServerStreaming",  #363 (line in Coconut source)
    (True, True): "BiDiStreaming"}  #364 (line in Coconut source)


def _procedure(scope: _Scope, service: str, method: T.Any) -> str:  #368 (line in Coconut source)
    """What Network.GRPC's clients and servers know one of a service's procedures by."""  #369 (line in Coconut source)
    _coconut_where_original_3 = identifierText(method.rpcMethodName)  #383 (line in Coconut source)
    _coconut_where_name_1 = f"{typeLikeName(service)}_{_coconut_where_original_3}"  #384 (line in Coconut source)
    _coconut_where_called_1 = lambda tp: _resolve(scope.names, scope.full, tp).name  #385 (line in Coconut source)


    return "\n".join([  #370 (line in Coconut source)
        f"{_coconut_where_name_1} = Protobuf(",  #371 (line in Coconut source)
        *(f"    {argument}," for argument in (  #372 (line in Coconut source)
            f'"{_join(scope.full, service)}"',  #373 (line in Coconut source)
            f'"{_coconut_where_original_3}"',  #374 (line in Coconut source)
            _coconut_where_called_1(method.rpcMethodRequestType),  #375 (line in Coconut source)
            _coconut_where_called_1(method.rpcMethodResponseType),  #376 (line in Coconut source)
            _STREAMING[  #377 (line in Coconut source)
                method.rpcMethodRequestStreaming, method.rpcMethodResponseStreaming  #378 (line in Coconut source)
            ] + "()")),  #379 (line in Coconut source)
        ")"])  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_procedure)  #368 (line in Coconut source)


def _fields_of(part: DotProtoMessagePart) -> T.Tuple[DotProtoField, ...]:  #388 (line in Coconut source)
    _coconut_case_match_to_0 = part  #389 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #390 (line in Coconut source)
    if TYPE_CHECKING:  #390 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #390 (line in Coconut source)
        _coconut_match_set_name_field = _coconut.unmatched  #390 (line in Coconut source)
        field = _coconut.unmatched  #390 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, DotProtoMessageField if TYPE_CHECKING or _coconut_type(DotProtoMessageField) is _coconut_type else _coconut_checkable(DotProtoMessageField)):  #390 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, DotProtoMessageField, 'DotProtoMessageField', 1)  # type: _coconut_matched_fields  #390 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #390 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_23[0]  #390 (line in Coconut source)
            _coconut_case_match_check_0 = True  #390 (line in Coconut source)
    if _coconut_case_match_check_0:  #390 (line in Coconut source)
        field = _coconut_match_set_name_field  #390 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #390 (line in Coconut source)
        return (field,)  #390 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #391 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #391 (line in Coconut source)
            fields = _coconut.unmatched  #391 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, DotProtoMessageOneOf if TYPE_CHECKING or _coconut_type(DotProtoMessageOneOf) is _coconut_type else _coconut_checkable(DotProtoMessageOneOf)):  #391 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #391 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #391 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_24[1]  #391 (line in Coconut source)
                _coconut_case_match_check_0 = True  #391 (line in Coconut source)
        if _coconut_case_match_check_0:  #391 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #391 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #391 (line in Coconut source)
            return fields  #391 (line in Coconut source)
    return ()  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #388 (line in Coconut source)


def _one_of(scope: _Scope, part: DotProtoMessageOneOf) -> str:  #395 (line in Coconut source)
    _coconut_where_mine_4 = scope.mine + typeLikeName(identifierText(part.name))  #400 (line in Coconut source)
    _coconut_where_first_0 = part.fields[0].dotProtoFieldNumber  #401 (line in Coconut source)

    def _coconut_where_option_0(numbered: (_coconut.typing.Tuple[int, DotProtoField])) -> (_coconut.typing.Tuple[str, str, str]):  #403 (line in Coconut source)
        i, field = numbered  #404 (line in Coconut source)
        original = identifierText(field.dotProtoFieldName)  #405 (line in Coconut source)
        name = safe_name(original)  #406 (line in Coconut source)
        expected = part.fields[i - 1].dotProtoFieldNumber + 1 if i else _coconut_where_first_0  #407 (line in Coconut source)
        tp = _type(scope, field.dotProtoFieldType)[0].rstrip("?")  #408 (line in Coconut source)
        return (  #409 (line in Coconut source)
            _coconut_where_mine_4 + typeLikeName(original),  #410 (line in Coconut source)
            name,  #411 (line in Coconut source)
            _annotated(tp, expected, name, field))  #412 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_option_0, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "DotProtoField": lambda: DotProtoField, "str": lambda: str})  #403 (line in Coconut source)


    return "\n".join([f"union {declared(_coconut_where_mine_4)}:", *(  #396 (line in Coconut source)
        f"    data {con}({declared(name)}: {tp})"  #397 (line in Coconut source)
        for con, name, tp in map(_coconut_where_option_0, enumerate(part.fields)))])  #398 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #395 (line in Coconut source)


def _message(  #416 (line in Coconut source)
    scope: _Scope,  #417 (line in Coconut source)
    original: str,  #418 (line in Coconut source)
    parent: str,  #419 (line in Coconut source)
    comment: str,  #420 (line in Coconut source)
    parts: T.Tuple[DotProtoMessagePart, ...]  #421 (line in Coconut source)
    ) -> str:  #422 (line in Coconut source)
    _coconut_where_end_0 = ":" if comment.strip() else ""  #431 (line in Coconut source)
    _coconut_where_there_0 = [part for part in parts if _fields_of(part)]  #432 (line in Coconut source)
    # (the number that each part would have, after the one before it)
    _coconut_where_expected_0 = scan(  #434 (line in Coconut source)
        lambda _, part: max((x.dotProtoFieldNumber for x in _fields_of(part))) + 1, _coconut_where_there_0, 1)  #435 (line in Coconut source)
    _coconut_where_fields_0 = ["    " + _field(scope, n, part) for n, part in zip(_coconut_where_expected_0, _coconut_where_there_0)]  #439 (line in Coconut source)


    return "\n".join([  #423 (line in Coconut source)
        *([] if parent or scope.mine == original else [f'@protoNamed("{original}")',]), *(  #424 (line in Coconut source)
            [f"data {declared(scope.mine)}(", *_coconut_where_fields_0, ")" + _coconut_where_end_0] if  #426 (line in Coconut source)
            _coconut_where_fields_0 else [f"data {declared(scope.mine)}(){_coconut_where_end_0}",]),  #427 (line in Coconut source)
        *_docstring(comment)])  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #416 (line in Coconut source)


if TYPE_CHECKING:  #442 (line in Coconut source)
    def _field(scope: _Scope, expected: int, part: DotProtoMessagePart) -> str:  #442 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #444 (line in Coconut source)
        if _coconut.isinstance(part, DotProtoMessageOneOf):  #444 (line in Coconut source)
            oneof_name = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOneOf)(part))[0]  #444 (line in Coconut source)
            options = _coconut.data_fields_tuple(_coconut.fields_of(DotProtoMessageOneOf)(part))[1]  #444 (line in Coconut source)
            _coconut_where_original_4 = identifierText(oneof_name)  #446 (line in Coconut source)
            _coconut_where_name_2 = safe_name(_coconut_where_original_4)  #447 (line in Coconut source)
            _coconut_where_tp_0 = f"{scope.mine}{typeLikeName(_coconut_where_original_4)}?"  #448 (line in Coconut source)
            _coconut_where_annotated_0 = _annotated(_coconut_where_tp_0, expected, _coconut_where_name_2, options[0]._replace(  #449 (line in Coconut source)
                dotProtoFieldName=oneof_name, dotProtoFieldOptions=()))  #450 (line in Coconut source)
            return f"{declared(_coconut_where_name_2)}: {_coconut_where_annotated_0} = None,"  #445 (line in Coconut source)

        (_coconut_where_field_0,) = _fields_of(part)  #454 (line in Coconut source)
        _coconut_where_name_3 = safe_name(identifierText(_coconut_where_field_0.dotProtoFieldName))  #455 (line in Coconut source)
        _coconut_where_tp_1, _coconut_where_default_0 = _type(scope, _coconut_where_field_0.dotProtoFieldType)  #456 (line in Coconut source)


        # Modules:


        return f"{declared(_coconut_where_name_3)}: {_annotated(_coconut_where_tp_1, expected, _coconut_where_name_3, _coconut_where_field_0)} = {_coconut_where_default_0},"  #453 (line in Coconut source)

else:  #442 (line in Coconut source)
    @_coconut_match_params('0 scope, expected, part', {"scope": '_Scope', "expected": 'int', "part": 'DotProtoMessagePart', "return": 'str'})  #442 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #442 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #442 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #442 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #442 (line in Coconut source)
        if not _coconut_match_check_4:  #444 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs) and ("expected" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #444 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_match_args[1]  #444 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2]  #444 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DotProtoMessageOneOf if TYPE_CHECKING or _coconut_type(DotProtoMessageOneOf) is _coconut_type else _coconut_checkable(DotProtoMessageOneOf)):  #444 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2)  # type: _coconut_matched_fields  #444 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #444 (line in Coconut source)
                        _coconut_match_set_name_oneof_name = _coconut_match_temp_26[0]  #444 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_26[1]  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_4 = True  #444 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #444 (line in Coconut source)
                        _coconut_match_check_4 = None  #444 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_25, DotProtoMessageOneOf, 'DotProtoMessageOneOf', 2, ())  #444 (line in Coconut source)
            if _coconut_match_check_4:  #444 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #444 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #444 (line in Coconut source)
                oneof_name = _coconut_match_set_name_oneof_name  #444 (line in Coconut source)
                options = _coconut_match_set_name_options  #444 (line in Coconut source)

                _coconut_where_original_4 = identifierText(oneof_name)  #446 (line in Coconut source)
                _coconut_where_name_2 = safe_name(_coconut_where_original_4)  #447 (line in Coconut source)
                _coconut_where_tp_0 = f"{scope.mine}{typeLikeName(_coconut_where_original_4)}?"  #448 (line in Coconut source)
                _coconut_where_annotated_0 = _annotated(_coconut_where_tp_0, expected, _coconut_where_name_2, options[0]._replace(  #449 (line in Coconut source)
                    dotProtoFieldName=oneof_name, dotProtoFieldOptions=()))  #450 (line in Coconut source)
                return f"{declared(_coconut_where_name_2)}: {_coconut_where_annotated_0} = None,"  #445 (line in Coconut source)


        if not _coconut_match_check_4:  #452 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("scope" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("expected" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("part" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("scope")  #452 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("expected")  #452 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("part")  #452 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_temp_27  #452 (line in Coconut source)
                _coconut_match_set_name_expected = _coconut_match_temp_28  #452 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_29  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_4 = True  #452 (line in Coconut source)
            if _coconut_match_check_4:  #452 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #452 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #452 (line in Coconut source)
                part = _coconut_match_set_name_part  #452 (line in Coconut source)

                (_coconut_where_field_0,) = _fields_of(part)  #454 (line in Coconut source)
                _coconut_where_name_3 = safe_name(identifierText(_coconut_where_field_0.dotProtoFieldName))  #455 (line in Coconut source)
                _coconut_where_tp_1, _coconut_where_default_0 = _type(scope, _coconut_where_field_0.dotProtoFieldType)  #456 (line in Coconut source)





                return f"{declared(_coconut_where_name_3)}: {_annotated(_coconut_where_tp_1, expected, _coconut_where_name_3, _coconut_where_field_0)} = {_coconut_where_default_0},"  #453 (line in Coconut source)


        if not _coconut_match_check_4:  #442 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #442 (line in Coconut source)




def renderModule(names: _Names, path: str, proto: DotProto) -> str:  #462 (line in Coconut source)
    """A file's module, from what the names in it mean."""  #463 (line in Coconut source)
    _coconut_where_package_0 = _package(proto)  #468 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(  #469 (line in Coconut source)
        proto.protoDefinitions,  #470 (line in Coconut source)
        key=lambda x: (not (isinstance)(x, DotProtoEnum), (isinstance)(x, DotProtoService)))  #471 (line in Coconut source)
    _coconut_where_definitions_0 = [  #473 (line in Coconut source)
        *flatten((_definitions(names, _coconut_where_package_0, "", x) for x in _coconut_where_in_order_0)),]  #474 (line in Coconut source)
    _coconut_where_body_0 = "\n".join(_coconut_where_definitions_0)  #476 (line in Coconut source)


    return "\n\n\n".join([  #464 (line in Coconut source)
        "\n".join([f'"""Types from {path}."""', "", *_imports(names, _coconut_where_body_0)]),  #465 (line in Coconut source)
        *_coconut_where_definitions_0]) + "\n"  #467 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderModule)  #462 (line in Coconut source)


def _imports(names: _Names, body: str) -> T.List[str]:  #479 (line in Coconut source)
    _coconut_where_is_used_0 = lambda name: _re.search(  #487 (line in Coconut source)
        fr"(?<![\w.\"]){_re.escape(name)}\b", body  #488 (line in Coconut source)
        ) is not None  #489 (line in Coconut source)
    _coconut_where_elsewhere_0 = [  #490 (line in Coconut source)
        (module, name)  #491 (line in Coconut source)
        for module, name in (  #492 (line in Coconut source)
            *_ALWAYS,  #493 (line in Coconut source)
            *((x.module, y) for x in names.values() for y in (x.name, x.first) if y))  #494 (line in Coconut source)
        if module and _coconut_where_is_used_0(name)]  #496 (line in Coconut source)
    _coconut_where_by_module_0 = collectby(_coconut.operator.itemgetter((0)), _coconut_where_elsewhere_0, value_func=_coconut.operator.itemgetter((1)))  #498 (line in Coconut source)


    return [  #480 (line in Coconut source)
        *(["import typing as T", ""] if "T." in body else []), *(  #481 (line in Coconut source)
            _import(module, sorted(frozenset(used)))  #483 (line in Coconut source)
            for module, used in sorted(_coconut_where_by_module_0.items()))]  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imports)  #479 (line in Coconut source)


def _import(module: str, names: T.List[str]) -> str:  #501 (line in Coconut source)
    return f"from {module} import {', '.join(names)}" if len(names) < 5 else (  #502 (line in Coconut source)
        "\n".join([f"from {module} import (", *(f"    {name}," for name in names), ")"]))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_import)  #501 (line in Coconut source)


_ALWAYS: T.Tuple[(_coconut.typing.Tuple[str, str]), ...] = (  #507 (line in Coconut source)
    ("prelude.base.io", "IO"),  #508 (line in Coconut source)
    ("prelude.Proto3.Suite.Class", "protoNamed"),  #509 (line in Coconut source)
    *(("prelude.Network.GRPC.Spec.RPC", name) for name in (  #510 (line in Coconut source)
        "Protobuf",  #511 (line in Coconut source)
        "NonStreaming",  #512 (line in Coconut source)
        "ClientStreaming",  #513 (line in Coconut source)
        "ServerStreaming",  #514 (line in Coconut source)
        "BiDiStreaming")),  #515 (line in Coconut source)
    *(("prelude.Proto3.Suite.Types", name) for name in (  #517 (line in Coconut source)
        "ProtoField", "Enumerated", "float32", "int32", "uint32", "uint64", "sint32",  #518 (line in Coconut source)
        "sint64", "fixed32", "fixed64", "sfixed32", "sfixed64")))  #519 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #507 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def compileDotProto(path: str, proto: DotProto) -> str:  #524 (line in Coconut source)
    """
    renderHsModuleForDotProto :: DotProto -> m String
    -- of a file that needs no others, apart from google.protobuf's. What's wrong is a
    --  CompileError
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(renderModule)({**_BUILT_IN, **_names_in("", proto)}, path, proto)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileDotProto)  #524 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def compileDotProtoFile(args: CompileArgs) -> IO[Either[CompileError, Unit]]:  #533 (line in Coconut source)
    """
    compileDotProtoFile :: CompileArgs -> IO (Either CompileError ())
    -- only the one file, as Haskell's: each file that it imports is compiled on its own
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _compile(args))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileDotProtoFile)  #533 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def compileDotProtoFileOrDie(args: CompileArgs) -> IO[Unit]:  #541 (line in Coconut source)
    """
    compileDotProtoFileOrDie :: CompileArgs -> IO ()
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(compileDotProtoFile(args).__fmap__)(_or_raise)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileDotProtoFileOrDie)  #541 (line in Coconut source)


if TYPE_CHECKING:  #548 (line in Coconut source)
    def _or_raise(result: Either[CompileError, Unit]) -> Unit:  #548 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #548 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #548 (line in Coconut source)
                pass  #548 (line in Coconut source)
            else:  #548 (line in Coconut source)
                _coconut.match_must_be_total(result)  #548 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #551 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #550 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #550 (line in Coconut source)
            return x  #550 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #551 (line in Coconut source)
            problem = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #551 (line in Coconut source)
            raise problem  #552 (line in Coconut source)


        raise _coconut.NotImplementedError  #548 (line in Coconut source)
else:  #548 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[CompileError, Unit]', "return": 'Unit'})  #548 (line in Coconut source)
    def _or_raise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #548 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #548 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #548 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #548 (line in Coconut source)
        if not _coconut_match_check_5:  #550 (line in Coconut source)
            if _coconut_match_args_len == 1:  #550 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #550 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Right, 'Right', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #550 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_5 = True  #550 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #550 (line in Coconut source)
                        _coconut_match_check_5 = None  #550 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_30, Right, 'Right', 1, ())  #550 (line in Coconut source)
            if _coconut_match_check_5:  #550 (line in Coconut source)
                x = _coconut_match_set_name_x  #550 (line in Coconut source)

                return x  #550 (line in Coconut source)

        if not _coconut_match_check_5:  #551 (line in Coconut source)
            if _coconut_match_args_len == 1:  #551 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #551 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Left, 'Left', 1)  # type: _coconut_matched_fields  #551 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #551 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_33[0]  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_5 = True  #551 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #551 (line in Coconut source)
                        _coconut_match_check_5 = None  #551 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_32, Left, 'Left', 1, ())  #551 (line in Coconut source)
            if _coconut_match_check_5:  #551 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #551 (line in Coconut source)

                raise problem  #552 (line in Coconut source)



        if not _coconut_match_check_5:  #548 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_raise', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #548 (line in Coconut source)




@_coconut_tco  #555 (line in Coconut source)
def _compile(args: CompileArgs) -> Either[CompileError, Unit]:  #555 (line in Coconut source)
    try:  #556 (line in Coconut source)
        proto = _read(args, args.inputProto)  #557 (line in Coconut source)
        names = {  #558 (line in Coconut source)
            **_BUILT_IN,  #559 (line in Coconut source)
            **_imported(args, _coconut.frozenset([args.inputProto]), proto, False),  #560 (line in Coconut source)
            **_names_in("", proto)}  #561 (line in Coconut source)
        text = renderModule(names, args.inputProto, proto)  #563 (line in Coconut source)
    except CompileError as problem:  #564 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problem)  #565 (line in Coconut source)
    parts = moduleName(args.inputProto).split(".")  #566 (line in Coconut source)
    folder = _Path(args.outputDir).joinpath(*parts[:-1])  #567 (line in Coconut source)
    folder.mkdir(parents=True, exist_ok=True)  #568 (line in Coconut source)
    (folder / f"{parts[-1]}.coco").write_text(text, encoding="utf-8")  #569 (line in Coconut source)
    return _coconut_tail_call_of(Right)(())  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compile)  #555 (line in Coconut source)


def _read(args: CompileArgs, path: str) -> DotProto:  #573 (line in Coconut source)
    files = [  #574 (line in Coconut source)
        file for x in args.includeDir for file in [_Path(x) / path,] if file.is_file()]  #575 (line in Coconut source)
    if not files:  #577 (line in Coconut source)
        raise CompileError(f"can't find {path} in {', '.join(args.includeDir)}")  #578 (line in Coconut source)
    _coconut_case_match_to_1 = parseProtoWithFile(path, files[0].read_text(encoding="utf-8"))  #579 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #580 (line in Coconut source)
    if TYPE_CHECKING:  #580 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #580 (line in Coconut source)
        _coconut_match_set_name_proto = _coconut.unmatched  #580 (line in Coconut source)
        proto = _coconut.unmatched  #580 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #580 (line in Coconut source)
        _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #580 (line in Coconut source)
        if _coconut_match_temp_34 is not None:  #580 (line in Coconut source)
            _coconut_match_set_name_proto = _coconut_match_temp_34[0]  #580 (line in Coconut source)
            _coconut_case_match_check_1 = True  #580 (line in Coconut source)
    if _coconut_case_match_check_1:  #580 (line in Coconut source)
        proto = _coconut_match_set_name_proto  #580 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #580 (line in Coconut source)
        return proto  #581 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #582 (line in Coconut source)
        if TYPE_CHECKING:  #582 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #582 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #582 (line in Coconut source)
            problem = _coconut.unmatched  #582 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #582 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #582 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #582 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_35[0]  #582 (line in Coconut source)
                _coconut_case_match_check_1 = True  #582 (line in Coconut source)
        if _coconut_case_match_check_1:  #582 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #582 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #582 (line in Coconut source)
            raise CompileError(errorBundlePretty(problem))  #583 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #579 (line in Coconut source)
        if TYPE_CHECKING:  #579 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #579 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #579 (line in Coconut source)
                _coconut.match_already_handled()  #579 (line in Coconut source)
            else:  #579 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #579 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #579 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #573 (line in Coconut source)


def _imported(  #586 (line in Coconut source)
    args: CompileArgs,  #587 (line in Coconut source)
    seen: T.FrozenSet[str],  #588 (line in Coconut source)
    proto: DotProto,  #589 (line in Coconut source)
    only_public: bool  #590 (line in Coconut source)
    ) -> _Names:  #591 (line in Coconut source)
    """The names that a file's imports bring, and what those import publicly."""  #592 (line in Coconut source)
    @_coconut_tco  #593 (line in Coconut source)
    def _coconut_where_names_from_0(path: str) -> T.Any:  #598 (line in Coconut source)
        other = _read(args, path)  #599 (line in Coconut source)
        return _coconut_tail_call_of({  #600 (line in Coconut source)
            **_imported(args, seen | _coconut.frozenset([path]), other, True),  #601 (line in Coconut source)
            **_names_in(args.modulePrefix + moduleName(path), other)  #602 (line in Coconut source)
            }.items)()  #603 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_names_from_0, None, lambda: {"str": lambda: str, "T": lambda: T})  #598 (line in Coconut source)


    return dict(flatten((_coconut_where_names_from_0(x.dotProtoImportPath) for x in proto.protoImports if (  #593 (line in Coconut source)
        x.dotProtoImportPath not in seen  #594 (line in Coconut source)
        and not x.dotProtoImportPath.startswith("google/protobuf/")  #595 (line in Coconut source)
        and (x.dotProtoImportQualifier == "public" or not only_public)))))  #596 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imported)  #586 (line in Coconut source)


__all__ = [  #606 (line in Coconut source)
    "CompileArgs",  #607 (line in Coconut source)
    "CompileError",  #608 (line in Coconut source)
    "moduleName",  #609 (line in Coconut source)
    "typeLikeName",  #610 (line in Coconut source)
    "renderModule",  #611 (line in Coconut source)
    "compileDotProto",  #612 (line in Coconut source)
    "compileDotProtoFile",  #613 (line in Coconut source)
    "compileDotProtoFileOrDie"]  #614 (line in Coconut source)
