#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff543d31

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_morpheus_subscriptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Morpheus.Subscriptions: the messages of a client, as morpheus-graphql's
own tests have them, and a server with both kinds of requests."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import json  #4 (line in Coconut source)

if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.State import execStateT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import state  #11 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #12 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.Morpheus import RootResolver  #14 (line in Coconut source)
from prelude.Data.Morpheus import deriveApp  #14 (line in Coconut source)
from prelude.Data.Morpheus.App import App  #15 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import SubscriptionField  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import publish  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import subscribe  #16 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions import Event  #21 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions import httpPubApp  #21 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions import webSocketsApp  #21 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import ClientConnectionStore  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import empty  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import publish as publishTo  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import storedChannels  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import storedSessions  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.ClientConnectionStore import toList  #22 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Stream import SubContext  #30 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions.Stream import runStreamWS  #30 (line in Coconut source)
from prelude.Data.UUID.V4 import nextRandom  #31 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #32 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #32 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #32 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #32 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  #32 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #35 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #36 (line in Coconut source)
from prelude.Network.Wai import strictRequestBody  #36 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #37 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #38 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #39 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #39 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #39 (line in Coconut source)
from prelude.Network.WebSockets import runClientWith  #39 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #39 (line in Coconut source)


class _coconut_union_Channel(_coconut.union_base):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Deities], _coconut.typing.Type[Humans]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Channel]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('Deities', 'Humans')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Channel = _coconut.class_named(_coconut_py_str('Channel'))(_coconut_union_Channel)  #44 (line in Coconut source)
class Deities(_coconut_union_Channel, _coconut.collections.namedtuple("Deities", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class Humans(_coconut_union_Channel, _coconut.collections.namedtuple("Humans", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)



if TYPE_CHECKING:  #44 (line in Coconut source)
    Channel: _coconut.typing.TypeAlias = Deities | Humans  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Channel.__union_variants__ = (Deities, Humans)  #44 (line in Coconut source)
    _coconut_union_Channel.__union__ = _coconut_union_Channel  #44 (line in Coconut source)
    Channel = _coconut_union_Channel  #44 (line in Coconut source)

class Info(_coconut.NamedTuple("Info", [("name", 'str'), ("age", 'int')])):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('name', 'age')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        name: str  #49 (line in Coconut source)
        age: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #49 (line in Coconut source)


class Character(_coconut.NamedTuple("Character", [("name", 'Monadic[str]'), ("age", 'Monadic[int]')])):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('name', 'age')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        name: Monadic[str]  #52 (line in Coconut source)
        age: Monadic[int]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #52 (line in Coconut source)


class Query(_coconut.NamedTuple("Query", [("queryField", 'Monadic[str]')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('queryField',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        queryField: Monadic[str]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queryField,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queryField',))  #55 (line in Coconut source)


class Mutation(_coconut.NamedTuple("Mutation", [("createDeity", '_coconut.typing.Callable[[Info], Monadic[Character]]'), ("createHuman", '_coconut.typing.Callable[[Info], Monadic[Character]]')])):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('createDeity', 'createHuman')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        createDeity: _coconut.typing.Callable[[Info], Monadic[Character]]  #58 (line in Coconut source)
        createHuman: _coconut.typing.Callable[[Info], Monadic[Character]]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (createDeity, createHuman,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('createDeity', 'createHuman'))  #58 (line in Coconut source)


class Subscription(_coconut.NamedTuple("Subscription", [("newDeity", 'SubscriptionField[Channel, Monadic[Character]]'), ("newHuman", 'SubscriptionField[Channel, Monadic[Character]]')])):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('newDeity', 'newHuman')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        newDeity: SubscriptionField[Channel, Monadic[Character]]  #64 (line in Coconut source)
        newHuman: SubscriptionField[Channel, Monadic[Character]]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (newDeity, newHuman,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('newDeity', 'newHuman'))  #64 (line in Coconut source)


def character(info: Info) -> Character:  #70 (line in Coconut source)
    return Character(pure(info.name), pure(info.age))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(character)  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def created(channel: Channel, info: Info) -> T.Any:  #73 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(publish([Event([channel,], info),]), pure(character(info)))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(created)  #73 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def heard(event: Event) -> T.Any:  #77 (line in Coconut source)
    return _coconut_tail_call_of(pure)(character(event.content))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heard)  #77 (line in Coconut source)


app: App = deriveApp(RootResolver(  #80 (line in Coconut source)
    Query(pure("")),  #81 (line in Coconut source)
    Mutation(_coconut_partial(created, Deities()), _coconut_partial(created, Humans())),  #82 (line in Coconut source)
    Subscription(subscribe(Deities(), pure(heard)), subscribe(Humans(), pure(heard)))))  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


# A client that's simulated, whose actions are a State of what it sends and gets:


class Simulation(_coconut.NamedTuple("Simulation", [("inputs", '_coconut.typing.Sequence[bytes]'), ("outputs", '_coconut.typing.Sequence[bytes]'), ("store", 'ClientConnectionStore')])):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('inputs', 'outputs', 'store')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        inputs: _coconut.typing.Sequence[bytes]  #90 (line in Coconut source)
        outputs: _coconut.typing.Sequence[bytes]  #90 (line in Coconut source)
        store: ClientConnectionStore  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputs, outputs, store,) = _coconut.data_field_getters(3)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    def __new__(cls,  #90 (line in Coconut source)
        inputs: _coconut.typing.Sequence[bytes],  #91 (line in Coconut source)
        outputs: _coconut.typing.Sequence[bytes]=[],  #92 (line in Coconut source)
        store: ClientConnectionStore=empty):  #93 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (inputs, outputs, store))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #90 (line in Coconut source)
        _field_defaults = {"outputs": __new__.__defaults__[0], "store": __new__.__defaults__[1]}  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputs', 'outputs', 'store'))  #90 (line in Coconut source)


_scope = SubContext(  #97 (line in Coconut source)
    state(lambda s: (s.inputs[0], s._replace(inputs=s.inputs[1:]))),  #98 (line in Coconut source)
    lambda text: modify(lambda s: s._replace(outputs=[*s.outputs, text])),  #99 (line in Coconut source)
    lambda func: modify(lambda s: s._replace(store=func(s.store))))  #100 (line in Coconut source)


client: T.Any = unIO(nextRandom())  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


def simulated(inputs: _coconut.typing.Sequence[bytes]) -> Simulation:  #107 (line in Coconut source)
    return reduce(  #108 (line in Coconut source)
        lambda s, _: unIO(execStateT(runStreamWS(_scope, app, client), s)),  #109 (line in Coconut source)
        inputs,  #110 (line in Coconut source)
        Simulation(inputs))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulated)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def published(s: Simulation, event: Event) -> Simulation:  #115 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(execStateT(publishTo(event, s.store), s))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(published)  #115 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def start(query: str, i: str) -> bytes:  #119 (line in Coconut source)
    return _coconut_tail_call_of(json.dumps({  #119 (line in Coconut source)
        "id": i,  #120 (line in Coconut source)
        "type": "subscribe",  #121 (line in Coconut source)
        "payload": {"variables": {}, "operationName": "MySubscription", "query": query}  #122 (line in Coconut source)
        }).encode)("utf-8")  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def stop(i: str) -> bytes:  #126 (line in Coconut source)
    return _coconut_tail_call_of(json.dumps({"id": i, "type": "complete"}).encode)("utf-8")  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop)  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def answer(i: str, value: str) -> bytes:  #129 (line in Coconut source)
    return _coconut_tail_call_of((f'{{"id":"{i}","type":"next","payload":{{"data":{value}}}}}').encode)("utf-8")  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer)  #129 (line in Coconut source)


init = b'{"type":"connection_init"}'  #133 (line in Coconut source)
acknowledged = b'{"type":"connection_ack"}'  #134 (line in Coconut source)

startDeity = _coconut_partial(start, "subscription MySubscription { newDeity { name , age }}")  #136 (line in Coconut source)
startHuman = _coconut_partial(start, "subscription MySubscription { newHuman { name , age }}")  #137 (line in Coconut source)


def sessions(s: Simulation) -> _coconut.typing.Sequence[str]:  #140 (line in Coconut source)
    return list(toList(s.store)[0][1].connectionSessionIds)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sessions)  #140 (line in Coconut source)


def test_unknown_types():  #143 (line in Coconut source)
    found = simulated([b'{ "type":"bla" }',])  #144 (line in Coconut source)
    assert found.inputs == []  #145 (line in Coconut source)
    assert found.outputs == [b"Error in $.type: Invalid type encountered.",]  #146 (line in Coconut source)
    assert toList(found.store) == []  #147 (line in Coconut source)



def test_connecting():  #150 (line in Coconut source)
    found = simulated([init,])  #151 (line in Coconut source)
    assert found.outputs == [acknowledged,]  #152 (line in Coconut source)
    assert [i for i, _ in toList(found.store)] == [client,]  #153 (line in Coconut source)
    assert simulated([init, b'{"type":"ping"}']).outputs == [  #154 (line in Coconut source)
        acknowledged,  #155 (line in Coconut source)
        b'{"type":"pong"}']  #156 (line in Coconut source)



def test_subscribing():  #160 (line in Coconut source)
    found = simulated([init, startDeity("1"), startDeity("5")])  #161 (line in Coconut source)
    assert found.outputs == [acknowledged,]  #162 (line in Coconut source)
    assert sessions(found) == ["1", "5"]  #163 (line in Coconut source)
    stopped = simulated([init, startDeity("1"), startDeity("5"), stop("1")])  #164 (line in Coconut source)
    assert sessions(stopped) == ["5",]  #165 (line in Coconut source)
    assert len(storedSessions(stopped.store)) == 1  #166 (line in Coconut source)
    assert [channel for channel, _ in storedChannels(stopped.store)] == [Deities(),]  #167 (line in Coconut source)



def test_publishing():  #170 (line in Coconut source)
    found = simulated([  #171 (line in Coconut source)
        init,  #172 (line in Coconut source)
        startDeity("1"),  #173 (line in Coconut source)
        startDeity("2"),  #174 (line in Coconut source)
        startDeity("3"),  #175 (line in Coconut source)
        startHuman("4"),  #176 (line in Coconut source)
        stop("1")])  #177 (line in Coconut source)
    told = reduce(published, [  #179 (line in Coconut source)
        Event([Deities(),], Info("Zeus", 1200)), Event([Humans(),], Info("Hercules", 18))]  #180 (line in Coconut source)
        , found)  #181 (line in Coconut source)
    assert told.outputs == [  #182 (line in Coconut source)
        acknowledged,  #183 (line in Coconut source)
        answer("2", '{"newDeity":{"name":"Zeus","age":1200}}'),  #184 (line in Coconut source)
        answer("3", '{"newDeity":{"name":"Zeus","age":1200}}'),  #185 (line in Coconut source)
        answer("4", '{"newHuman":{"name":"Hercules","age":18}}')]  #186 (line in Coconut source)
    assert sessions(told) == ["2", "3", "4"]  #188 (line in Coconut source)



def test_problems():  #191 (line in Coconut source)
    assert simulated([b'{"type":"subscribe"}',]).outputs == [b'"id" was not provided',]  #192 (line in Coconut source)
    assert simulated([b'{"type":"next"}',]).outputs == [b'Unknown Request type "next".',]  #193 (line in Coconut source)
    (_, mutation) = simulated([  #194 (line in Coconut source)
        init,  #195 (line in Coconut source)
        start('mutation MySubscription { createDeity(name: "a", age: 1) { name }}', "1")  #196 (line in Coconut source)
        ]).outputs  #197 (line in Coconut source)
    assert json.loads(mutation) == {  #198 (line in Coconut source)
        "id": "1",  #199 (line in Coconut source)
        "type": "error",  #200 (line in Coconut source)
        "payload": {"errors": [  #201 (line in Coconut source)
            {"message": "websocket can only handle subscriptions, not mutations"},]}}  #202 (line in Coconut source)


# Without a WebSocket:



create = '{"query": "mutation { createDeity(name: \\"Zeus\\", age: 3) { name age } }"}'  #210 (line in Coconut source)


def test_requests():  #213 (line in Coconut source)
    @do  #214 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #215 (line in Coconut source)
    async def asked() -> IO[T.Any]:  #215 (line in Coconut source)
        events = await newIORef([])  #216 (line in Coconut source)
        found = await httpPubApp([lambda e: modifyIORef(events, (_coconut_complex_partial(_coconut.operator.add, {1: [e,]}, 2, ()))),], app, create)  #217 (line in Coconut source)
        told = await readIORef(events)  #218 (line in Coconut source)
        return pure((found, told))  #219 (line in Coconut source)


    (found, told) = unIO(asked())  #221 (line in Coconut source)
    assert json.loads(found) == {"data": {"createDeity": {"name": "Zeus", "age": 3}}}  #222 (line in Coconut source)
    assert told == [Event([Deities(),], Info("Zeus", 3)),]  #223 (line in Coconut source)
    # events that nobody asked for are dropped
    assert json.loads(unIO(httpPubApp([], app, create))) == json.loads(found)  #225 (line in Coconut source)
    subscription = json.dumps({"query": "subscription { newDeity { name } }"})  #226 (line in Coconut source)
    assert json.loads(unIO(httpPubApp([const(pure(())),], app, subscription))) == {  #227 (line in Coconut source)
        "errors": [{"message": "http server can't handle subscription"},]}  #228 (line in Coconut source)


# With one:



def test_server():  #235 (line in Coconut source)
    @do  #236 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #237 (line in Coconut source)
    async def serve() -> IO[T.Any]:  #237 (line in Coconut source)
        sockets, publishEvent = await webSocketsApp(app)  #238 (line in Coconut source)

        @do  #240 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #241 (line in Coconut source)
        async def backup(request: T.Any, respond: T.Any) -> IO[T.Any]:  #241 (line in Coconut source)
            body = await strictRequestBody(request)  #242 (line in Coconut source)
            found = await httpPubApp([publishEvent,], app, body)  #243 (line in Coconut source)
            return respond(responseLBS(status200, [], found))  #244 (line in Coconut source)


        return withApplication(  #246 (line in Coconut source)
            pure(websocketsOr(defaultConnectionOptions, sockets, backup)), used)  #247 (line in Coconut source)


    @_coconut_tco  #250 (line in Coconut source)
    def used(port: int) -> IO[T.Any]:  #250 (line in Coconut source)
        return _coconut_tail_call_of(runClientWith)(  #250 (line in Coconut source)
            "127.0.0.1", port, "/", defaultConnectionOptions,  #251 (line in Coconut source)
            [(mk(b"Sec-WebSocket-Protocol"), b"graphql-transport-ws"),],  #252 (line in Coconut source)
            _coconut_partial(subscribed, port))  #253 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(used, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #250 (line in Coconut source)


    @do  #256 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #257 (line in Coconut source)
    async def subscribed(port: int, connection: Connection) -> IO[T.Any]:  #257 (line in Coconut source)
        await sendTextData(connection, init)  #258 (line in Coconut source)
        ready = await receiveData(bytes, connection)  #259 (line in Coconut source)
        await sendTextData(connection, startDeity("a"))  #260 (line in Coconut source)
        await sendTextData(connection, b'{"type":"ping"}')  #261 (line in Coconut source)
        # by when it has been subscribed
        pong = await receiveData(bytes, connection)  #263 (line in Coconut source)
        manager = await newManager(defaultManagerSettings)  #264 (line in Coconut source)
        response = await httpLbs(  #265 (line in Coconut source)
            parseRequest_(f"POST http://127.0.0.1:{port}/")._replace(  #266 (line in Coconut source)
                requestBody=RequestBodyBS(create.encode("utf-8"))),  #267 (line in Coconut source)
            manager)  #269 (line in Coconut source)
        told = await receiveData(bytes, connection)  #271 (line in Coconut source)
        return pure((ready, pong, response.responseBody, told))  #272 (line in Coconut source)


    zeus = {"name": "Zeus", "age": 3}  #274 (line in Coconut source)
    assert [json.loads(x) for x in unIO(serve())] == [  #275 (line in Coconut source)
        {"type": "connection_ack"},  #276 (line in Coconut source)
        {"type": "pong"},  #277 (line in Coconut source)
        {"data": {"createDeity": zeus}},  #278 (line in Coconut source)
        {"id": "a", "type": "next", "payload": {"data": {"newDeity": zeus}}}]  #279 (line in Coconut source)
