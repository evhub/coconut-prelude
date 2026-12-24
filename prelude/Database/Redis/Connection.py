#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x64f495dd

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Database/Redis/Connection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Connection: connections to a server or a cluster, which are
pools: runRedis can be used from many threads at once.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import ssl as _ssl  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Exception import bracketOnError  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Monad import forM_  #14 (line in Coconut source)
from prelude.Control.Monad import when  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #15 (line in Coconut source)
from prelude.Data.IORef import IORef  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
from prelude.Data.Pool import Pool  #17 (line in Coconut source)
from prelude.Data.Pool import defaultPoolConfig  #17 (line in Coconut source)
from prelude.Data.Pool import destroyAllResources  #17 (line in Coconut source)
from prelude.Data.Pool import newPool  #17 (line in Coconut source)
from prelude.Data.Pool import setNumStripes  #17 (line in Coconut source)
from prelude.Data.Pool import setPoolLabel  #17 (line in Coconut source)
from prelude.Data.Pool import tryWithResource  #17 (line in Coconut source)
from prelude.Data.Pool import withResource  #17 (line in Coconut source)
from prelude.Database.Redis.Commands.Cluster import OK  #21 (line in Coconut source)
from prelude.Database.Redis.Commands.Cluster import ClusterSlotsNode  #21 (line in Coconut source)
from prelude.Database.Redis.Commands.Cluster import ClusterSlotsResponse  #21 (line in Coconut source)
from prelude.Database.Redis.Commands.Cluster import clusterInfo  #21 (line in Coconut source)
from prelude.Database.Redis.Commands.Cluster import clusterSlots  #21 (line in Coconut source)
from prelude.Database.Redis.Commands.Cluster import command  #21 (line in Coconut source)
from prelude.Database.Redis.Commands.Connection import AuthOpts  #24 (line in Coconut source)
from prelude.Database.Redis.Commands.Connection import authOpts  #24 (line in Coconut source)
from prelude.Database.Redis.Commands.Connection import ping  #24 (line in Coconut source)
from prelude.Database.Redis.Commands.Connection import select  #24 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectAddr  #25 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectAddrHostPort  #25 (line in Coconut source)
from prelude.Database.Redis.Core import Redis  #26 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #26 (line in Coconut source)
from prelude.Database.Redis.Core import runRedisClusteredInternal  #26 (line in Coconut source)
from prelude.Database.Redis.Core import runRedisInternal  #26 (line in Coconut source)
from prelude.Database.Redis.Hooks import Hooks  #29 (line in Coconut source)
from prelude.Database.Redis.Hooks import defaultHooks  #29 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #30 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #31 (line in Coconut source)
import prelude.Database.Redis.Cluster as _Cluster  #32 (line in Coconut source)
import prelude.Database.Redis.ProtocolPipelining as _PP  #33 (line in Coconut source)


class _coconut_union_Connection(_coconut.union_base):  #36 (line in Coconut source)
    """
    data Connection
    -- a pool of connections, that threads take turns with; for a cluster, each
    --  is connected to several nodes
    """  #41 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NonClusteredConnection], _coconut.typing.Type[ClusteredConnection]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Connection]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('NonClusteredConnection', 'ClusteredConnection')  #36 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Connection'))(_coconut_union_Connection)  #36 (line in Coconut source)
class NonClusteredConnection(_coconut_union_Connection, _coconut.typing.NamedTuple("NonClusteredConnection", [("pool", 'Pool[_PP.Connection]')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('pool',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        pool: Pool[_PP.Connection]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pool,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pool',))  #42 (line in Coconut source)
class ClusteredConnection(_coconut_union_Connection, _coconut.typing.NamedTuple("ClusteredConnection", [("pool", 'Pool[_Cluster.Connection]'), ("refreshShardMap", 'IO[_Cluster.ShardMap]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('pool', 'refreshShardMap')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        pool: Pool[_Cluster.Connection]  #43 (line in Coconut source)
        refreshShardMap: IO[_Cluster.ShardMap]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pool, refreshShardMap,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pool', 'refreshShardMap'))  #43 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    Connection = NonClusteredConnection | ClusteredConnection  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_Connection.__union_variants__ = (NonClusteredConnection, ClusteredConnection)  #36 (line in Coconut source)
    _coconut_union_Connection.__union__ = _coconut_union_Connection  #36 (line in Coconut source)
    Connection = _coconut_union_Connection  #36 (line in Coconut source)

class ConnInfo(_coconut.typing.NamedTuple("ConnInfo", [("connectAddr", 'ConnectAddr'), ("connectAuth", 'Maybe[ByteString]'), ("connectUsername", 'Maybe[ByteString]'), ("connectDatabase", 'int'), ("connectMaxConnections", 'int'), ("connectNumStripes", 'Maybe[int]'), ("connectMaxIdleTime", 'float'), ("connectTimeout", 'Maybe[float]'), ("connectTLSParams", 'Maybe[_ssl.SSLContext]'), ("connectHooks", 'Hooks'), ("connectPoolLabel", 'str')])):  #49 (line in Coconut source)
    """
    data ConnectInfo = ConnInfo {..}
    -- how to connect: where to; the password, if there is one, and the user's
    --  name; which of the server's databases to use; how many connections
    --  there can be at once, and how many seconds they're kept while they're
    --  not used; how long connecting can take; and, for TLS, one of the ssl
    --  module's contexts, such as Just(ssl.create_default_context())
    """  #69 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('connectAddr', 'connectAuth', 'connectUsername', 'connectDatabase', 'connectMaxConnections', 'connectNumStripes', 'connectMaxIdleTime', 'connectTimeout', 'connectTLSParams', 'connectHooks', 'connectPoolLabel')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        connectAddr: ConnectAddr  #49 (line in Coconut source)
        connectAuth: Maybe[ByteString]  #49 (line in Coconut source)
        connectUsername: Maybe[ByteString]  #49 (line in Coconut source)
        connectDatabase: int  #49 (line in Coconut source)
        connectMaxConnections: int  #49 (line in Coconut source)
        connectNumStripes: Maybe[int]  #49 (line in Coconut source)
        connectMaxIdleTime: float  #49 (line in Coconut source)
        connectTimeout: Maybe[float]  #49 (line in Coconut source)
        connectTLSParams: Maybe[_ssl.SSLContext]  #49 (line in Coconut source)
        connectHooks: Hooks  #49 (line in Coconut source)
        connectPoolLabel: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectAddr, connectAuth, connectUsername, connectDatabase, connectMaxConnections, connectNumStripes, connectMaxIdleTime, connectTimeout, connectTLSParams, connectHooks, connectPoolLabel,) = _coconut.data_field_getters(11)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    def __new__(cls,  #49 (line in Coconut source)
        connectAddr: ConnectAddr=ConnectAddrHostPort("localhost", 6379),  #50 (line in Coconut source)
        connectAuth: Maybe[ByteString]=nothing,  #51 (line in Coconut source)
        connectUsername: Maybe[ByteString]=nothing,  #52 (line in Coconut source)
        connectDatabase: int=0,  #53 (line in Coconut source)
        connectMaxConnections: int=50,  #54 (line in Coconut source)
        connectNumStripes: Maybe[int]=Just(1),  #55 (line in Coconut source)
        connectMaxIdleTime: float=30.0,  #56 (line in Coconut source)
        connectTimeout: Maybe[float]=nothing,  #57 (line in Coconut source)
        connectTLSParams: Maybe[_ssl.SSLContext]=nothing,  #58 (line in Coconut source)
        connectHooks: Hooks=defaultHooks,  #59 (line in Coconut source)
        connectPoolLabel: str=""):  #60 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connectAddr, connectAuth, connectUsername, connectDatabase, connectMaxConnections, connectNumStripes, connectMaxIdleTime, connectTimeout, connectTLSParams, connectHooks, connectPoolLabel))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #49 (line in Coconut source)
        _field_defaults = {"connectAddr": __new__.__defaults__[0], "connectAuth": __new__.__defaults__[1], "connectUsername": __new__.__defaults__[2], "connectDatabase": __new__.__defaults__[3], "connectMaxConnections": __new__.__defaults__[4], "connectNumStripes": __new__.__defaults__[5], "connectMaxIdleTime": __new__.__defaults__[6], "connectTimeout": __new__.__defaults__[7], "connectTLSParams": __new__.__defaults__[8], "connectHooks": __new__.__defaults__[9], "connectPoolLabel": __new__.__defaults__[10]}  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectAddr', 'connectAuth', 'connectUsername', 'connectDatabase', 'connectMaxConnections', 'connectNumStripes', 'connectMaxIdleTime', 'connectTimeout', 'connectTLSParams', 'connectHooks', 'connectPoolLabel'))  #49 (line in Coconut source)

ConnectInfo = ConnInfo  #72 (line in Coconut source)

#: defaultConnectInfo :: ConnectInfo -- localhost, port 6379, and no password
defaultConnectInfo: ConnInfo = ConnInfo()  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


class ConnectError(Exception):  #78 (line in Coconut source)
    """
    data ConnectError = ConnectAuthError Reply | ConnectSelectError Reply
    -- the server's reply, when it didn't accept the password, or there's no
    --  such database
    """  #83 (line in Coconut source)


class ConnectAuthError(ConnectError):  #86 (line in Coconut source)
    """The password is wrong."""  #87 (line in Coconut source)


class ConnectSelectError(ConnectError):  #90 (line in Coconut source)
    """There's no such database."""  #91 (line in Coconut source)


@do  #94 (line in Coconut source)
async def _accepted(  #95 (line in Coconut source)
    cmd: Redis[Either[Reply, T.Any]],  #96 (line in Coconut source)
    error: _coconut.typing.Callable[[Reply], Exception]  #97 (line in Coconut source)
    ) -> Redis[Unit]:  #98 (line in Coconut source)
    _coconut_case_match_to_0 = await cmd  #99 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #100 (line in Coconut source)
        _coconut_match_set_name_reply = _coconut_sentinel  #100 (line in Coconut source)
        reply = _coconut_sentinel  #100 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #100 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #100 (line in Coconut source)
            _coconut_match_set_name_reply = _coconut_match_temp_0[0]  #100 (line in Coconut source)
            _coconut_case_match_check_0 = True  #100 (line in Coconut source)
    if _coconut_case_match_check_0:  #100 (line in Coconut source)
        reply = _coconut_match_set_name_reply  #100 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
        return liftIO(throwIO(error(reply)))  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #102 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                _coconut_case_match_check_0 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
            return pure(())  #103 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #99 (line in Coconut source)
                _coconut.match_already_handled()  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #99 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accepted)  #94 (line in Coconut source)


@do  #106 (line in Coconut source)
async def _introduced(info: ConnInfo) -> Redis[Unit]:  #107 (line in Coconut source)
    """What a new connection starts with."""  #108 (line in Coconut source)
    await forM_(info.connectAuth, lambda password: _accepted(  #109 (line in Coconut source)
        authOpts(password, AuthOpts(info.connectUsername)), ConnectAuthError))  #110 (line in Coconut source)
    return when(info.connectDatabase != 0, _accepted(  #112 (line in Coconut source)
        select(info.connectDatabase), ConnectSelectError))  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_introduced)  #106 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def createConnection(info: ConnInfo) -> IO[_PP.Connection]:  #117 (line in Coconut source)
    """
    createConnection :: ConnectInfo -> IO Connection
    -- one connection, that isn't in a pool
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(  #122 (line in Coconut source)
        _PP.connectWithHooks(  #123 (line in Coconut source)
            info.connectAddr,  #124 (line in Coconut source)
            (fmap)(lambda seconds: round(seconds * 1e6),  #125 (line in Coconut source)
            info.connectTimeout), info.connectTLSParams,  #126 (line in Coconut source)
            info.connectHooks),  #127 (line in Coconut source)
        _PP.disconnect,  #129 (line in Coconut source)
        lambda conn: (fmap)(const(conn), runRedisInternal(conn, _introduced(info))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createConnection)  #117 (line in Coconut source)


class ClusterConnectError(Exception):  #134 (line in Coconut source)
    """
    newtype ClusterConnectError = ClusterConnectError Reply
    -- the server's reply, when it isn't part of a cluster
    """  #138 (line in Coconut source)


class ClusterDownError(Exception):  #141 (line in Coconut source)
    """
    newtype ClusterDownError = ClusterDownError ClusterInfoResponse
    -- not all of the cluster's slots are available
    """  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _shard_map(host: str, slots: ClusterSlotsResponse) -> _Cluster.ShardMap:  #148 (line in Coconut source)
    """Which shard has each slot, where a node that doesn't know its own address is at host."""  #149 (line in Coconut source)
    return _coconut_tail_call_of(_Cluster.ShardMap)({  #150 (line in Coconut source)
        slot: shard  #151 (line in Coconut source)
        for entry, shard in (  #152 (line in Coconut source)
            (entry, _Cluster.Shard(  #153 (line in Coconut source)
                _node(host, _Cluster.Master(), entry.clusterSlotsResponseEntryMaster), [  #154 (line in Coconut source)
                    *map(  #156 (line in Coconut source)
                        _coconut_partial(_node, host, _Cluster.Slave()),  #157 (line in Coconut source)
                        entry.clusterSlotsResponseEntryReplicas),]  #158 (line in Coconut source)
            )) for entry in slots.clusterSlotsResponseEntries)  #161 (line in Coconut source)
        for slot in range(  #163 (line in Coconut source)
            entry.clusterSlotsResponseEntryStartSlot,  #164 (line in Coconut source)
            entry.clusterSlotsResponseEntryEndSlot + 1)})  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shard_map)  #148 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _node(host: str, role: _Cluster.NodeRole, node: ClusterSlotsNode) -> _Cluster.Node:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_Cluster.Node)(  #171 (line in Coconut source)
        node.clusterSlotsNodeID,  #172 (line in Coconut source)
        role,  #173 (line in Coconut source)
        node.clusterSlotsNodeIP.decode() or host,  #174 (line in Coconut source)
        node.clusterSlotsNodePort)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #170 (line in Coconut source)


def _host(info: ConnInfo) -> str:  #179 (line in Coconut source)
    _coconut_where_addr_0 = info.connectAddr  #181 (line in Coconut source)


    return _coconut_where_addr_0.host if (isinstance)(_coconut_where_addr_0, ConnectAddrHostPort) else "localhost"  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_host)  #179 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #185 (line in Coconut source)

@do  #184 (line in Coconut source)
async def _ask(info: ConnInfo, cmd: Returning[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #185 (line in Coconut source)
    """What the server that info is for says to a command, on a connection of its own."""  #186 (line in Coconut source)
    result = await bracket(  #187 (line in Coconut source)
        createConnection(info), _PP.disconnect, _coconut_complex_partial(runRedisInternal, {1: cmd}, 2, ()))  #188 (line in Coconut source)
    return either(_coconut_base_compose(ClusterConnectError, (throwIO, 0, False)), pure, result)  #190 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _refreshed(  #193 (line in Coconut source)
    info: ConnInfo,  #194 (line in Coconut source)
    shardMap: IORef[_Cluster.ShardMap]  #195 (line in Coconut source)
    ) -> IO[_Cluster.ShardMap]:  #196 (line in Coconut source)
    """Ask which nodes have which slots, of any node that answers."""  #197 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _first_answer(info, _Cluster.nodes(unIO(readIORef(shardMap)))))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refreshed)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _first_answer(info: ConnInfo, nodes: _coconut.typing.Sequence[_Cluster.Node]) -> _Cluster.ShardMap:  #201 (line in Coconut source)
    _coconut_where_ask_0 = lambda address: (fmap)(_coconut_partial(_shard_map, address[0]), _ask(  #203 (line in Coconut source)
        info._replace(connectAddr=ConnectAddrHostPort(*address)), clusterSlots))  #204 (line in Coconut source)
    _coconut_where_answers_0 = reiterable(map(  #206 (line in Coconut source)
        lambda address: safe_call(unIO, _coconut_where_ask_0(address)),  #207 (line in Coconut source)
        dict.fromkeys((node.address for node in nodes))))  #208 (line in Coconut source)


    return _coconut_tail_call_of(((_coconut_where_answers_0[0] if (__coconut_none_coalesce_0__ := next(filter(bool, _coconut_where_answers_0), None)) is None else __coconut_none_coalesce_0__)).unwrap)()  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_answer)  #201 (line in Coconut source)


def _open_node(info: ConnInfo, host: str, port: int) -> _PP.Connection:  #212 (line in Coconut source)
    """A connection to a cluster's node, which only has one database."""  #213 (line in Coconut source)
    try:  #214 (line in Coconut source)
        return unIO(createConnection(info._replace(  #215 (line in Coconut source)
            connectAddr=ConnectAddrHostPort(host, port), connectDatabase=0)))  #216 (line in Coconut source)
    except ConnectAuthError as error:  #218 (line in Coconut source)
        raise _Cluster.ClusterAuthError(host, port, error.args[0]) from None  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open_node)  #212 (line in Coconut source)


@do  #222 (line in Coconut source)
async def connectCluster(info: ConnInfo) -> IO[Connection]:  #223 (line in Coconut source)
    """
    connectCluster :: ConnectInfo -> IO Connection
    -- connects to the cluster that a server is part of. SELECT, MOVE, SCAN,
    --  and CONFIG aren't for a whole cluster, but just for one of its nodes
    """  #228 (line in Coconut source)
    slots = await _ask(info, clusterSlots)  #229 (line in Coconut source)
    infos = await _ask(info, command)  #230 (line in Coconut source)
    shardMap = await newIORef(_shard_map(_host(info), slots))  #231 (line in Coconut source)
    return (fmap)(lambda pool: ClusteredConnection(pool, _refreshed(info, shardMap)), _pool_for(  #232 (line in Coconut source)
        info,  #233 (line in Coconut source)
        _Cluster.connect(infos, shardMap, _coconut_partial(_open_node, info), info.connectHooks),  #234 (line in Coconut source)
        _Cluster.disconnect))  #235 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectCluster)  #222 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def checkedConnectCluster(info: ConnInfo) -> IO[Connection]:  #239 (line in Coconut source)
    """
    checkedConnectCluster :: ConnectInfo -> IO Connection
    -- connectCluster, throwing an exception if part of the cluster is down
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(connectCluster(info), disconnect, _checked)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkedConnectCluster)  #239 (line in Coconut source)


@do  #247 (line in Coconut source)
async def _checked(conn: Connection) -> IO[Connection]:  #248 (line in Coconut source)
    _coconut_case_match_to_1 = await runRedis(conn, clusterInfo)  #249 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #250 (line in Coconut source)
    if TYPE_CHECKING:  #250 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #250 (line in Coconut source)
        _coconut_match_set_name_info = _coconut_sentinel  #250 (line in Coconut source)
        info = _coconut_sentinel  #250 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #250 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #250 (line in Coconut source)
            _coconut_match_set_name_info = _coconut_match_temp_2[0]  #250 (line in Coconut source)
            _coconut_case_match_check_1 = True  #250 (line in Coconut source)
    if _coconut_case_match_check_1:  #250 (line in Coconut source)
        info = _coconut_match_set_name_info  #250 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #250 (line in Coconut source)
        return pure(conn) if info.clusterInfoResponseState == OK() else (  #251 (line in Coconut source)
            throwIO(ClusterDownError(info)))  #252 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #254 (line in Coconut source)
            _coconut_match_set_name_reply = _coconut_sentinel  #254 (line in Coconut source)
            reply = _coconut_sentinel  #254 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #254 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #254 (line in Coconut source)
                _coconut_match_set_name_reply = _coconut_match_temp_3[0]  #254 (line in Coconut source)
                _coconut_case_match_check_1 = True  #254 (line in Coconut source)
        if _coconut_case_match_check_1:  #254 (line in Coconut source)
            reply = _coconut_match_set_name_reply  #254 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #254 (line in Coconut source)
            return throwIO(ClusterConnectError(reply))  #255 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #249 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #249 (line in Coconut source)
                _coconut.match_already_handled()  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #249 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #247 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def _pool_for(info: ConnInfo, create: IO[_coconut_typevar_A_1], free: _coconut.typing.Callable[[_coconut_typevar_A_1], IO[T.Any]]) -> IO[Pool[_coconut_typevar_A_1]]:  #258 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_base_compose(_coconut_partial(setNumStripes, info.connectNumStripes),  #260 (line in Coconut source)
        (_coconut_partial(setPoolLabel, info.connectPoolLabel), 0, False),  #261 (line in Coconut source)
        (newPool, 0, False)))))(  #262 (line in Coconut source)
        defaultPoolConfig(create, free, info.connectMaxIdleTime, info.connectMaxConnections))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pool_for)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def connect(info: ConnInfo) -> IO[Connection]:  #266 (line in Coconut source)
    """
    connect :: ConnectInfo -> IO Connection
    -- a pool of connections to a server, which the first command connects to
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #271 (line in Coconut source)
        NonClusteredConnection,  #272 (line in Coconut source)
        _pool_for(info, createConnection(info), _PP.disconnect))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #266 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def checkedConnect(info: ConnInfo) -> IO[Connection]:  #276 (line in Coconut source)
    """
    checkedConnect :: ConnectInfo -> IO Connection
    -- connect, throwing an exception if the server can't be reached
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(  #281 (line in Coconut source)
        connect(info), disconnect, lambda conn: (fmap)(const(conn), runRedis(conn, ping)))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkedConnect)  #276 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def disconnect(conn: Connection) -> IO[Unit]:  #286 (line in Coconut source)
    """
    disconnect :: Connection -> IO ()
    -- closes all of the connections that aren't being used
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(destroyAllResources)(conn.pool)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disconnect)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def withConnect(info: ConnInfo, action: _coconut.typing.Callable[[Connection], T.Any]) -> T.Any:  #294 (line in Coconut source)
    """
    withConnect :: (MonadMask m, MonadIO m) => ConnectInfo -> (Connection -> m c) -> m c
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(liftIO(connect(info)), _coconut_base_compose(disconnect, (liftIO, 0, False)), action)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withConnect)  #294 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def withCheckedConnect(info: ConnInfo, action: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #301 (line in Coconut source)
    """
    withCheckedConnect :: ConnectInfo -> (Connection -> IO c) -> IO c
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(checkedConnect(info), disconnect, action)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCheckedConnect)  #301 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def runRedis(conn: Connection, redis: Redis[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #308 (line in Coconut source)
        """
    runRedis :: Connection -> Redis a -> IO a
    -- runs a computation with one of the pool's connections, waiting for one
    --  if they're all being used
    """  #308 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #308 (line in Coconut source)
            if _coconut.isinstance(conn, NonClusteredConnection) or _coconut.isinstance(conn, ClusteredConnection):  #308 (line in Coconut source)
                pass  #308 (line in Coconut source)
            else:  #308 (line in Coconut source)
                _coconut.match_must_be_total(conn)  #308 (line in Coconut source)
        if _coconut.isinstance(conn, NonClusteredConnection):  #315 (line in Coconut source)
            _coconut_case_pool_0 = conn.pool  #315 (line in Coconut source)
            return withResource(  #315 (line in Coconut source)
                _coconut_case_pool_0, _coconut_complex_partial(runRedisInternal, {1: redis}, 2, ()))  #316 (line in Coconut source)
        if _coconut.isinstance(conn, ClusteredConnection):  #318 (line in Coconut source)
            _coconut_case_pool_1 = conn.pool  #318 (line in Coconut source)
            refresh = conn.refreshShardMap  #318 (line in Coconut source)
            return withResource(  #318 (line in Coconut source)
                _coconut_case_pool_1, _coconut_complex_partial(runRedisClusteredInternal, {1: refresh, 2: redis}, 3, ()))  #319 (line in Coconut source)


        raise _coconut.NotImplementedError  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('1 conn, redis', {"conn": 'Connection'})  #308 (line in Coconut source)
    def runRedis(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
        """
    runRedis :: Connection -> Redis a -> IO a
    -- runs a computation with one of the pool's connections, waiting for one
    --  if they're all being used
    """  #308 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #308 (line in Coconut source)
        if not _coconut_match_check_0:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("redis" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #315 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("redis")  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NonClusteredConnection):  #315 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is NonClusteredConnection and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, NonClusteredConnection, 'NonClusteredConnection', 1)  #315 (line in Coconut source)
                    _coconut_match_set_name_redis = _coconut_match_temp_5  #315 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_pool = _coconut_match_temp_6[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_0 = True  #315 (line in Coconut source)
            if _coconut_match_check_0:  #315 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #315 (line in Coconut source)
                redis = _coconut_match_set_name_redis  #315 (line in Coconut source)

                return _coconut_tail_call_of(withResource)(  #315 (line in Coconut source)
                    pool, _coconut_complex_partial(runRedisInternal, {1: redis}, 2, ()))  #316 (line in Coconut source)

        if not _coconut_match_check_0:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("redis" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #318 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("redis")  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ClusteredConnection):  #318 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is ClusteredConnection and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, ClusteredConnection, 'ClusteredConnection', 2)  #318 (line in Coconut source)
                    _coconut_match_set_name_redis = _coconut_match_temp_8  #318 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #318 (line in Coconut source)
                        _coconut_match_set_name_pool = _coconut_match_temp_9[0]  #318 (line in Coconut source)
                        _coconut_match_set_name_refresh = _coconut_match_temp_9[1]  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_0 = True  #318 (line in Coconut source)
            if _coconut_match_check_0:  #318 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #318 (line in Coconut source)
                refresh = _coconut_match_set_name_refresh  #318 (line in Coconut source)
                redis = _coconut_match_set_name_redis  #318 (line in Coconut source)

                return _coconut_tail_call_of(withResource)(  #318 (line in Coconut source)
                    pool, _coconut_complex_partial(runRedisClusteredInternal, {1: refresh, 2: redis}, 3, ()))  #319 (line in Coconut source)



        if _coconut_match_check_0 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runRedis[A]', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




if TYPE_CHECKING:  #323 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    def runRedisNonBlocking(conn: Connection, redis: Redis[_coconut_typevar_A_4]) -> IO[Maybe[_coconut_typevar_A_4]]:  #323 (line in Coconut source)
        """
    runRedisNonBlocking :: Connection -> Redis a -> IO (Maybe a)
    -- runRedis, or Nothing if all of the connections are being used
    """  #323 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #323 (line in Coconut source)
            if _coconut.isinstance(conn, NonClusteredConnection) or _coconut.isinstance(conn, ClusteredConnection):  #323 (line in Coconut source)
                pass  #323 (line in Coconut source)
            else:  #323 (line in Coconut source)
                _coconut.match_must_be_total(conn)  #323 (line in Coconut source)
        if _coconut.isinstance(conn, NonClusteredConnection):  #329 (line in Coconut source)
            _coconut_case_pool_2 = conn.pool  #329 (line in Coconut source)
            return tryWithResource(  #329 (line in Coconut source)
                _coconut_case_pool_2, _coconut_complex_partial(runRedisInternal, {1: redis}, 2, ()))  #330 (line in Coconut source)
        if _coconut.isinstance(conn, ClusteredConnection):  #332 (line in Coconut source)
            _coconut_case_pool_3 = conn.pool  #332 (line in Coconut source)
            refresh = conn.refreshShardMap  #332 (line in Coconut source)
            return tryWithResource(  #332 (line in Coconut source)
                _coconut_case_pool_3, _coconut_complex_partial(runRedisClusteredInternal, {1: refresh, 2: redis}, 3, ()))  #333 (line in Coconut source)


        raise _coconut.NotImplementedError  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    @_coconut_match_params('1 conn, redis', {"conn": 'Connection'})  #323 (line in Coconut source)
    def runRedisNonBlocking(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)
        """
    runRedisNonBlocking :: Connection -> Redis a -> IO (Maybe a)
    -- runRedis, or Nothing if all of the connections are being used
    """  #323 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #323 (line in Coconut source)
        if not _coconut_match_check_1:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("redis" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #329 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("redis")  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, NonClusteredConnection):  #329 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is NonClusteredConnection and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, NonClusteredConnection, 'NonClusteredConnection', 1)  #329 (line in Coconut source)
                    _coconut_match_set_name_redis = _coconut_match_temp_11  #329 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_pool = _coconut_match_temp_12[0]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_1 = True  #329 (line in Coconut source)
            if _coconut_match_check_1:  #329 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #329 (line in Coconut source)
                redis = _coconut_match_set_name_redis  #329 (line in Coconut source)

                return _coconut_tail_call_of(tryWithResource)(  #329 (line in Coconut source)
                    pool, _coconut_complex_partial(runRedisInternal, {1: redis}, 2, ()))  #330 (line in Coconut source)

        if not _coconut_match_check_1:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("redis" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("redis")  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ClusteredConnection):  #332 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is ClusteredConnection and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, ClusteredConnection, 'ClusteredConnection', 2)  #332 (line in Coconut source)
                    _coconut_match_set_name_redis = _coconut_match_temp_14  #332 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_pool = _coconut_match_temp_15[0]  #332 (line in Coconut source)
                        _coconut_match_set_name_refresh = _coconut_match_temp_15[1]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_1 = True  #332 (line in Coconut source)
            if _coconut_match_check_1:  #332 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #332 (line in Coconut source)
                refresh = _coconut_match_set_name_refresh  #332 (line in Coconut source)
                redis = _coconut_match_set_name_redis  #332 (line in Coconut source)

                return _coconut_tail_call_of(tryWithResource)(  #332 (line in Coconut source)
                    pool, _coconut_complex_partial(runRedisClusteredInternal, {1: refresh, 2: redis}, 3, ()))  #333 (line in Coconut source)



        if _coconut_match_check_1 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runRedisNonBlocking[A]', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




if TYPE_CHECKING:  #337 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def withRawConnection(conn: Connection, func: _coconut.typing.Callable[[_PP.Connection], IO[_coconut_typevar_A_5]]) -> IO[_coconut_typevar_A_5]:  #337 (line in Coconut source)
        """Use a connection to a server, or to one of a cluster's nodes, for something else."""  #337 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #337 (line in Coconut source)
            if _coconut.isinstance(conn, NonClusteredConnection) or _coconut.isinstance(conn, ClusteredConnection):  #337 (line in Coconut source)
                pass  #337 (line in Coconut source)
            else:  #337 (line in Coconut source)
                _coconut.match_must_be_total(conn)  #337 (line in Coconut source)
        if _coconut.isinstance(conn, NonClusteredConnection):  #340 (line in Coconut source)
            _coconut_case_pool_4 = conn.pool  #340 (line in Coconut source)
            return withResource(_coconut_case_pool_4, func)  #340 (line in Coconut source)
        if _coconut.isinstance(conn, ClusteredConnection):  #341 (line in Coconut source)
            _coconut_case_pool_5 = conn.pool  #341 (line in Coconut source)
            return withResource(  #341 (line in Coconut source)
                _coconut_case_pool_5, lambda cluster: func(cluster.at(cluster.masters()[0])))  #342 (line in Coconut source)


        raise _coconut.NotImplementedError  #337 (line in Coconut source)
else:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    @_coconut_match_params('1 conn, func', {"conn": 'Connection'})  #337 (line in Coconut source)
    def withRawConnection(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)
        """Use a connection to a server, or to one of a cluster's nodes, for something else."""  #337 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #337 (line in Coconut source)
        if not _coconut_match_check_2:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #340 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NonClusteredConnection):  #340 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is NonClusteredConnection and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, NonClusteredConnection, 'NonClusteredConnection', 1)  #340 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17  #340 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_pool = _coconut_match_temp_18[0]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_2 = True  #340 (line in Coconut source)
            if _coconut_match_check_2:  #340 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #340 (line in Coconut source)
                func = _coconut_match_set_name_func  #340 (line in Coconut source)

                return _coconut_tail_call_of(withResource)(pool, func)  #340 (line in Coconut source)

        if not _coconut_match_check_2:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ClusteredConnection):  #341 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is ClusteredConnection and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, ClusteredConnection, 'ClusteredConnection', 2)  #341 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_20  #341 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_pool = _coconut_match_temp_21[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_2 = True  #341 (line in Coconut source)
            if _coconut_match_check_2:  #341 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #341 (line in Coconut source)
                func = _coconut_match_set_name_func  #341 (line in Coconut source)

                return _coconut_tail_call_of(withResource)(  #341 (line in Coconut source)
                    pool, lambda cluster: func(cluster.at(cluster.masters()[0])))  #342 (line in Coconut source)



        if _coconut_match_check_2 is False:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withRawConnection[A]', _coconut_match_args, _coconut_match_kwargs)  #337 (line in Coconut source)




__all__ = [  #346 (line in Coconut source)
    "Connection",  #347 (line in Coconut source)
    "NonClusteredConnection",  #348 (line in Coconut source)
    "ConnectInfo",  #349 (line in Coconut source)
    "ConnInfo",  #350 (line in Coconut source)
    "defaultConnectInfo",  #351 (line in Coconut source)
    "ConnectError",  #352 (line in Coconut source)
    "ConnectAuthError",  #353 (line in Coconut source)
    "ConnectSelectError",  #354 (line in Coconut source)
    "createConnection",  #355 (line in Coconut source)
    "connect",  #356 (line in Coconut source)
    "checkedConnect", "disconnect", "withConnect", "withCheckedConnect", "runRedis",  #357 (line in Coconut source)
    "runRedisNonBlocking",  #358 (line in Coconut source)
    "ClusteredConnection",  #359 (line in Coconut source)
    "connectCluster",  #360 (line in Coconut source)
    "checkedConnectCluster",  #361 (line in Coconut source)
    "ClusterConnectError", "ClusterDownError", "withRawConnection"]  #362 (line in Coconut source)
