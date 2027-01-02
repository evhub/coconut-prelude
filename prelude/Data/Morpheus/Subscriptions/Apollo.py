#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89ffa2b1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Subscriptions/Apollo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Subscriptions.Apollo: the messages that GraphQL's clients and
servers send each other over a WebSocket (the protocol "graphql-transport-ws").
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Bounded  #8 (line in Coconut source)
from prelude.base.deriving import Enum  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.enum import enumFromTo  #10 (line in Coconut source)
from prelude.base.enum import maxBound  #10 (line in Coconut source)
from prelude.base.enum import minBound  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Aeson import String  #13 (line in Coconut source)
from prelude.Data.Aeson import Value  #13 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #13 (line in Coconut source)
from prelude.Data.Aeson import encode  #13 (line in Coconut source)
from prelude.Data.Aeson import field  #13 (line in Coconut source)
from prelude.Data.Aeson import fieldMaybe  #13 (line in Coconut source)
from prelude.Data.Aeson import object  #13 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #13 (line in Coconut source)
from prelude.Data.Aeson import withObject  #13 (line in Coconut source)
from prelude.Data.Bifunctor import first  #16 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLRequest  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLResponse  #17 (line in Coconut source)
from prelude.Network.WebSockets import AcceptRequest  #18 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #18 (line in Coconut source)
from prelude.Network.WebSockets import PendingConnection  #18 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequestWith  #18 (line in Coconut source)
from prelude.Network.WebSockets import getRequestSubprotocols  #18 (line in Coconut source)
from prelude.Network.WebSockets.Http import RequestHead  #25 (line in Coconut source)


@deriving(Enum, Bounded)  #28 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ApolloMessageType'))  #29 (line in Coconut source)
class _coconut_union_ApolloMessageType(_coconut.union_base):  #29 (line in Coconut source)
    """
    data ApolloMessageType
      = GqlConnectionAck | GqlConnectionError | GqlData | GqlError | GqlComplete
      | GqlConnectionInit | GqlSubscribe | GqlPing | GqlPong
    """  #34 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GqlConnectionAck], _coconut.typing.Type[GqlConnectionError], _coconut.typing.Type[GqlData], _coconut.typing.Type[GqlError], _coconut.typing.Type[GqlComplete], _coconut.typing.Type[GqlConnectionInit], _coconut.typing.Type[GqlSubscribe], _coconut.typing.Type[GqlPing], _coconut.typing.Type[GqlPong]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ApolloMessageType]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('GqlConnectionAck', 'GqlConnectionError', 'GqlData', 'GqlError', 'GqlComplete', 'GqlConnectionInit', 'GqlSubscribe', 'GqlPing', 'GqlPong')  #29 (line in Coconut source)

    @_coconut_tco  #46 (line in Coconut source)
    def __toJSON__(self: ApolloMessageType) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
        return _coconut_tail_call_of(String)(messageName(self))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, ApolloMessageType]:  #49 (line in Coconut source)
        _coconut_case_match_to_0 = v  #50 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #51 (line in Coconut source)
            name = _coconut.unmatched  #51 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #51 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, String, 'String', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #51 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                _coconut_case_match_check_0 = True  #51 (line in Coconut source)
        if _coconut_case_match_check_0:  #51 (line in Coconut source)
            name = _coconut_match_set_name_name  #51 (line in Coconut source)
        if _coconut_case_match_check_0 and not (name in _types):  #51 (line in Coconut source)
            _coconut_case_match_check_0 = False  #51 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                assert name in _types  #51 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_types[name])  #51 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Invalid type encountered.")  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
class GqlConnectionAck(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlConnectionAck", ()), _coconut.union_variant):  #35 (line in Coconut source)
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

class GqlConnectionError(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlConnectionError", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class GqlData(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlData", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class GqlError(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlError", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class GqlComplete(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlComplete", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class GqlConnectionInit(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlConnectionInit", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class GqlSubscribe(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlSubscribe", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class GqlPing(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlPing", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class GqlPong(_coconut_union_ApolloMessageType, _coconut.collections.namedtuple("GqlPong", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    ApolloMessageType: _coconut.typing.TypeAlias = GqlConnectionAck | GqlConnectionError | GqlData | GqlError | GqlComplete | GqlConnectionInit | GqlSubscribe | GqlPing | GqlPong  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_ApolloMessageType.__union_variants__ = (GqlConnectionAck, GqlConnectionError, GqlData, GqlError, GqlComplete, GqlConnectionInit, GqlSubscribe, GqlPing, GqlPong)  #29 (line in Coconut source)
    _coconut_union_ApolloMessageType.__union__ = _coconut_union_ApolloMessageType  #29 (line in Coconut source)
    ApolloMessageType = _coconut_union_ApolloMessageType  #29 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    def messageName(tp: ApolloMessageType) -> str:  #55 (line in Coconut source)
        """
    apolloResponseToProtocolMsgType :: ApolloMessageType -> Text
    """  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(tp, GqlConnectionAck) or _coconut.isinstance(tp, GqlConnectionError) or _coconut.isinstance(tp, GqlConnectionInit) or _coconut.isinstance(tp, GqlData) or _coconut.isinstance(tp, GqlError) or _coconut.isinstance(tp, GqlComplete) or _coconut.isinstance(tp, GqlSubscribe) or _coconut.isinstance(tp, GqlPing) or _coconut.isinstance(tp, GqlPong):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #55 (line in Coconut source)
        if _coconut.isinstance(tp, GqlConnectionAck):  #60 (line in Coconut source)
            return "connection_ack"  #60 (line in Coconut source)
        if _coconut.isinstance(tp, GqlConnectionError):  #61 (line in Coconut source)
            return "connection_error"  #61 (line in Coconut source)
        if _coconut.isinstance(tp, GqlConnectionInit):  #62 (line in Coconut source)
            return "connection_init"  #62 (line in Coconut source)
        if _coconut.isinstance(tp, GqlData):  #63 (line in Coconut source)
            return "next"  #63 (line in Coconut source)
        if _coconut.isinstance(tp, GqlError):  #64 (line in Coconut source)
            return "error"  #64 (line in Coconut source)
        if _coconut.isinstance(tp, GqlComplete):  #65 (line in Coconut source)
            return "complete"  #65 (line in Coconut source)
        if _coconut.isinstance(tp, GqlSubscribe):  #66 (line in Coconut source)
            return "subscribe"  #66 (line in Coconut source)
        if _coconut.isinstance(tp, GqlPing):  #67 (line in Coconut source)
            return "ping"  #67 (line in Coconut source)
        if _coconut.isinstance(tp, GqlPong):  #68 (line in Coconut source)
            return "pong"  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_match_params('1 tp', {"tp": 'ApolloMessageType', "return": 'str'})  #55 (line in Coconut source)
    def messageName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    apolloResponseToProtocolMsgType :: ApolloMessageType -> Text
    """  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, GqlConnectionAck):  #60 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, GqlConnectionAck, 'GqlConnectionAck', 0)  #60 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)

                return "connection_ack"  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, GqlConnectionError):  #61 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, GqlConnectionError, 'GqlConnectionError', 0)  #61 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                return "connection_error"  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, GqlConnectionInit):  #62 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, GqlConnectionInit, 'GqlConnectionInit', 0)  #62 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return "connection_init"  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, GqlData):  #63 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, GqlData, 'GqlData', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return "next"  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, GqlError):  #64 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, GqlError, 'GqlError', 0)  #64 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return "error"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, GqlComplete):  #65 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, GqlComplete, 'GqlComplete', 0)  #65 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)

                return "complete"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, GqlSubscribe):  #66 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, GqlSubscribe, 'GqlSubscribe', 0)  #66 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)

                return "subscribe"  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, GqlPing):  #67 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, GqlPing, 'GqlPing', 0)  #67 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)

                return "ping"  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, GqlPong):  #68 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, GqlPong, 'GqlPong', 0)  #68 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)

                return "pong"  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def messageName', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




_types: T.Mapping[str, ApolloMessageType] = {  #71 (line in Coconut source)
    messageName(tp): tp  #72 (line in Coconut source)
    for tp in enumFromTo(minBound(ApolloMessageType), maxBound(ApolloMessageType))}  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_ApolloSubscription(_coconut.typing.Tuple['Maybe[str]', 'ApolloMessageType', 'Maybe[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #77 (line in Coconut source)
        __match_args__ = ('apolloId', 'apolloType', 'apolloPayload')  #77 (line in Coconut source)
        def __new__(cls,  #77 (line in Coconut source)
            apolloId: 'Maybe[str]',  #78 (line in Coconut source)
            apolloType: 'ApolloMessageType',  #79 (line in Coconut source)
            apolloPayload: 'Maybe[_coconut_typevar_A_0]'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def apolloId(self) -> 'Maybe[str]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def apolloType(self) -> 'ApolloMessageType':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def apolloPayload(self) -> 'Maybe[_coconut_typevar_A_0]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_ApolloSubscription(_coconut.NamedTuple("ApolloSubscription", [("apolloId", 'Maybe[str]'), ("apolloType", 'ApolloMessageType'), ("apolloPayload", 'Maybe[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class ApolloSubscription(_coconut_data_fields_ApolloSubscription[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #77 (line in Coconut source)
    """
    data ApolloSubscription payload = ApolloSubscription
      { apolloId :: Maybe ID, apolloType :: ApolloMessageType
      , apolloPayload :: Maybe payload }
    """  #86 (line in Coconut source)

    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('apolloId', 'apolloType', 'apolloPayload')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        apolloId: Maybe[str]  #77 (line in Coconut source)
        apolloType: ApolloMessageType  #77 (line in Coconut source)
        apolloPayload: Maybe[_coconut_typevar_A_0]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (apolloId, apolloType, apolloPayload,) = _coconut.data_field_getters(3)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def __toJSON__(self) -> Value:  #88 (line in Coconut source)
        return _coconut_tail_call_of(object)([  #88 (line in Coconut source)
            *_given("id", self.apolloId),  #89 (line in Coconut source)
            ("type", toJSON(self.apolloType)),  #90 (line in Coconut source)
            *_given("payload", self.apolloPayload)])  #91 (line in Coconut source)


    @staticmethod  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __parseJSON__(  #95 (line in Coconut source)
        v: Value,  #96 (line in Coconut source)
        payload: T.Any=Value  #97 (line in Coconut source)
        ) -> Either[str, ApolloSubscription[T.Any]]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("ApolloSubscription", _coconut_partial(_subscription, payload), v)  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('apolloId', 'apolloType', 'apolloPayload'))  #99 (line in Coconut source)

@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _subscription(  #103 (line in Coconut source)
    payload: T.Any,  #104 (line in Coconut source)
    obj: T.Mapping[str, Value]  #105 (line in Coconut source)
    ) -> Either[str, ApolloSubscription[T.Any]]:  #106 (line in Coconut source)
    found_id = await fieldMaybe(obj, "id", str)  #107 (line in Coconut source)
    found_type = await field(obj, "type", ApolloMessageType)  #108 (line in Coconut source)
    found = await fieldMaybe(obj, "payload", payload)  #109 (line in Coconut source)
    return Right(ApolloSubscription(found_id, found_type, found))  #110 (line in Coconut source)



@_coconut_tco  #113 (line in Coconut source)
def _given(key: str, x: Maybe[T.Any]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Value])]:  #113 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda y: [(key, toJSON(y)),], x)  #114 (line in Coconut source)


# Opening a connection:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given)  #113 (line in Coconut source)


_protocols: _coconut.typing.Sequence[bytes] = [b"graphql-subscriptions", b"graphql-ws", b"graphql-transport-ws"]  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def acceptApolloRequest(pending: PendingConnection) -> IO[Connection]:  #123 (line in Coconut source)
    """
    acceptApolloRequest :: MonadIO m => PendingConnection -> m Connection
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(acceptRequestWith)(pending, acceptApolloSubProtocol(pending.pendingRequest))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptApolloRequest)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def acceptApolloSubProtocol(head: RequestHead) -> AcceptRequest:  #130 (line in Coconut source)
    """
    acceptApolloSubProtocol :: RequestHead -> AcceptRequest
    """  #133 (line in Coconut source)
    _coconut_case_match_to_1 = getRequestSubprotocols(head)  #134 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #135 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #135 (line in Coconut source)
        name = _coconut.unmatched  #135 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #135 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_1[0]  #135 (line in Coconut source)
        _coconut_case_match_check_1 = True  #135 (line in Coconut source)
    if _coconut_case_match_check_1:  #135 (line in Coconut source)
        name = _coconut_match_set_name_name  #135 (line in Coconut source)
    if _coconut_case_match_check_1 and not (name in _protocols):  #135 (line in Coconut source)
        _coconut_case_match_check_1 = False  #135 (line in Coconut source)

    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #135 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [name]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            assert name in _protocols  #135 (line in Coconut source)
        return _coconut_tail_call_of(AcceptRequest)(Just(name))  #135 (line in Coconut source)
    return _coconut_tail_call_of(AcceptRequest)()  #136 (line in Coconut source)


# Messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acceptApolloSubProtocol)  #130 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def toApolloResponse(  #142 (line in Coconut source)
    tp: ApolloMessageType,  #143 (line in Coconut source)
    i: Maybe[str]=nothing,  #144 (line in Coconut source)
    response: Maybe[GQLResponse]=nothing  #145 (line in Coconut source)
    ) -> bytes:  #146 (line in Coconut source)
    """
    toApolloResponse :: ApolloMessageType -> Maybe ID -> Maybe GQLResponse -> ByteString
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(encode)(ApolloSubscription(i, tp, response))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toApolloResponse)  #142 (line in Coconut source)


class _coconut_union_ApolloAction(_coconut.union_base):  #153 (line in Coconut source)
    """
    data ApolloAction
      = SessionStop ID | SessionStart ID GQLRequest | ConnectionInit | Ping
    """  #157 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SessionStop], _coconut.typing.Type[SessionStart], _coconut.typing.Type[ConnectionInit], _coconut.typing.Type[Ping]], ...]]'  #153 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ApolloAction]]'  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        _coconut_union_variants = ('SessionStop', 'SessionStart', 'ConnectionInit', 'Ping')  #153 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ApolloAction = _coconut.class_named(_coconut_py_str('ApolloAction'))(_coconut_union_ApolloAction)  #153 (line in Coconut source)
class SessionStop(_coconut_union_ApolloAction, _coconut.NamedTuple("SessionStop", [("session", 'str')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('session',)  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        session: str  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (session,) = _coconut.data_field_getters(1)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('session',))  #158 (line in Coconut source)
class SessionStart(_coconut_union_ApolloAction, _coconut.NamedTuple("SessionStart", [("session", 'str'), ("request", 'GQLRequest')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('session', 'request')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        session: str  #159 (line in Coconut source)
        request: GQLRequest  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (session, request,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('session', 'request'))  #159 (line in Coconut source)
class ConnectionInit(_coconut_union_ApolloAction, _coconut.collections.namedtuple("ConnectionInit", ()), _coconut.union_variant):  #160 (line in Coconut source)
    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ()  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)

class Ping(_coconut_union_ApolloAction, _coconut.collections.namedtuple("Ping", ()), _coconut.union_variant):  #161 (line in Coconut source)
    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ()  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)



if TYPE_CHECKING:  #153 (line in Coconut source)
    ApolloAction: _coconut.typing.TypeAlias = SessionStop | SessionStart | ConnectionInit | Ping  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    _coconut_union_ApolloAction.__union_variants__ = (SessionStop, SessionStart, ConnectionInit, Ping)  #153 (line in Coconut source)
    _coconut_union_ApolloAction.__union__ = _coconut_union_ApolloAction  #153 (line in Coconut source)
    ApolloAction = _coconut_union_ApolloAction  #153 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def apolloFormat(message: bytes) -> Either[bytes, ApolloAction]:  #164 (line in Coconut source)
    """
    apolloFormat :: ByteString -> Either ByteString ApolloAction
    -- what a client's message asks for, or what's wrong with it
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(first)(  #169 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")),  #170 (line in Coconut source)
        eitherDecode(ApolloSubscription[Value], message).__bind__(_action))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apolloFormat)  #164 (line in Coconut source)


@do  #175 (line in Coconut source)
@_coconut_lazy_annotated  #176 (line in Coconut source)
async def _action(message: ApolloSubscription[Value]) -> Either[str, ApolloAction]:  #176 (line in Coconut source)
    _coconut_case_match_to_2 = message.apolloType  #177 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #178 (line in Coconut source)
    if TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #178 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, GqlConnectionInit):  #178 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_case_match_to_2, GqlConnectionInit, 'GqlConnectionInit', 0)  #178 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #178 (line in Coconut source)
            _coconut_case_match_check_2 = True  #178 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #178 (line in Coconut source)
        return Right(ConnectionInit())  #179 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, GqlPing):  #180 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_case_match_to_2, GqlPing, 'GqlPing', 0)  #180 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #180 (line in Coconut source)
                _coconut_case_match_check_2 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #180 (line in Coconut source)
            return Right(Ping())  #181 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #182 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, GqlSubscribe):  #182 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_2, GqlSubscribe, 'GqlSubscribe', 0)  #182 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #182 (line in Coconut source)
                _coconut_case_match_check_2 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #182 (line in Coconut source)
            session = await _needed("id", message.apolloId)  #183 (line in Coconut source)
            payload = await _needed("payload", message.apolloPayload)  #184 (line in Coconut source)
            return _request(payload).__fmap__(_coconut_partial(SessionStart, session))  #185 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #186 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, GqlComplete):  #186 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_2, GqlComplete, 'GqlComplete', 0)  #186 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #186 (line in Coconut source)
                _coconut_case_match_check_2 = True  #186 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #186 (line in Coconut source)
            return _needed("id", message.apolloId).__fmap__(SessionStop)  #187 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #188 (line in Coconut source)
        if TYPE_CHECKING:  #188 (line in Coconut source)
            tp = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #188 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_2, (GqlConnectionInit, GqlPing, GqlSubscribe, GqlComplete))  #188 (line in Coconut source)
        tp = _coconut_case_match_to_2  #188 (line in Coconut source)
        return Left(f'Unknown Request type "{messageName(tp)}".')  #189 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def _needed(name: str, x: Maybe[_coconut_typevar_A_1]) -> Either[str, _coconut_typevar_A_1]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(f'"{name}" was not provided'), Right, x)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed)  #192 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def _request(payload: Value) -> Either[str, GQLRequest]:  #196 (line in Coconut source)
    return _coconut_tail_call_of(withObject)("ApolloPayload", _request_of, payload)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #196 (line in Coconut source)


@do  #200 (line in Coconut source)
@_coconut_lazy_annotated  #201 (line in Coconut source)
async def _request_of(obj: T.Mapping[str, Value]) -> Either[str, GQLRequest]:  #201 (line in Coconut source)
    name = await fieldMaybe(obj, "operationName", str)  #202 (line in Coconut source)
    query = await fieldMaybe(obj, "query", str).__bind__(_coconut_partial(_needed, "payload.query"))  #203 (line in Coconut source)
    variables = await fieldMaybe(obj, "variables")  #204 (line in Coconut source)
    return Right(GQLRequest(query, name, variables))  #205 (line in Coconut source)



__all__ = [  #208 (line in Coconut source)
    "acceptApolloRequest",  #209 (line in Coconut source)
    "acceptApolloSubProtocol",  #210 (line in Coconut source)
    "ApolloAction",  #211 (line in Coconut source)
    "apolloFormat",  #212 (line in Coconut source)
    "ApolloMessageType",  #213 (line in Coconut source)
    "ApolloSubscription",  #214 (line in Coconut source)
    "messageName",  #215 (line in Coconut source)
    "SessionStart",  #216 (line in Coconut source)
    "SessionStop",  #217 (line in Coconut source)
    "toApolloResponse"]  #218 (line in Coconut source)
