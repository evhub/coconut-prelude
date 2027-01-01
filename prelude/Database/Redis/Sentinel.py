#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9bded588

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Database/Redis/Sentinel.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Sentinel: connecting to whichever server is the master, by
asking Redis Sentinels, which make a replica the new master when it fails.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar_  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #12 (line in Coconut source)
from prelude.Control.Exception import bracket  #13 (line in Coconut source)
from prelude.Control.Exception import catch  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Monad import when  #14 (line in Coconut source)
from prelude.Database.Redis.Connection import ConnInfo  #15 (line in Coconut source)
from prelude.Database.Redis.Connection import Connection  #15 (line in Coconut source)
from prelude.Database.Redis.Connection import connect as _connect  #15 (line in Coconut source)
from prelude.Database.Redis.Connection import defaultConnectInfo  #15 (line in Coconut source)
from prelude.Database.Redis.Connection import disconnect  #15 (line in Coconut source)
from prelude.Database.Redis.Connection import runRedis as _run  #15 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectAddrHostPort  #23 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectionLostException  #23 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectTimeout  #23 (line in Coconut source)
from prelude.Database.Redis.Core import Redis  #26 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #26 (line in Coconut source)
from prelude.Database.Redis.Protocol import Error  #27 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #28 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    _Sentinel = _coconut.TypeAliasType("_Sentinel", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _Sentinel = _coconut_type_alias('_Sentinel', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #30 (line in Coconut source)



class SentinelConnectInfo(_coconut.NamedTuple("SentinelConnectInfo", [("connectSentinels", '_coconut.typing.Sequence[_Sentinel]'), ("connectMasterName", 'ByteString'), ("connectBaseInfo", 'ConnInfo')])):  #33 (line in Coconut source)
    """
    data SentinelConnectInfo = SentinelConnectInfo {..}
    -- the hosts and ports of some sentinels; what they call the master; and how
    --  to connect to it, except for where it is
    """  #42 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('connectSentinels', 'connectMasterName', 'connectBaseInfo')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        connectSentinels: _coconut.typing.Sequence[_Sentinel]  #33 (line in Coconut source)
        connectMasterName: ByteString  #33 (line in Coconut source)
        connectBaseInfo: ConnInfo  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connectSentinels, connectMasterName, connectBaseInfo,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls,  #33 (line in Coconut source)
        connectSentinels: _coconut.typing.Sequence[_Sentinel],  #34 (line in Coconut source)
        connectMasterName: ByteString,  #35 (line in Coconut source)
        connectBaseInfo: ConnInfo=defaultConnectInfo):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (connectSentinels, connectMasterName, connectBaseInfo))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #33 (line in Coconut source)
        _field_defaults = {"connectBaseInfo": __new__.__defaults__[0]}  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connectSentinels', 'connectMasterName', 'connectBaseInfo'))  #33 (line in Coconut source)

class RedisSentinelException(Exception):  #45 (line in Coconut source)
    """
    data RedisSentinelException = NoSentinels (NonEmpty (HostName, PortNumber))
    -- none of the sentinels knew where the master is
    """  #49 (line in Coconut source)


NoSentinels = RedisSentinelException  #52 (line in Coconut source)


class _Current(_coconut.NamedTuple("_Current", [("checkFailover", 'bool'), ("number", 'int'), ("info", 'SentinelConnectInfo'), ("masterInfo", 'ConnInfo'), ("connection", 'Connection')])):  #55 (line in Coconut source)
    """
    The connection to the master, where number goes up each time that it's
    checked, so that a failure of one that was replaced since is ignored.
    """  #65 (line in Coconut source)


    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('checkFailover', 'number', 'info', 'masterInfo', 'connection')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        checkFailover: bool  #55 (line in Coconut source)
        number: int  #55 (line in Coconut source)
        info: SentinelConnectInfo  #55 (line in Coconut source)
        masterInfo: ConnInfo  #55 (line in Coconut source)
        connection: Connection  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (checkFailover, number, info, masterInfo, connection,) = _coconut.data_field_getters(5)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('checkFailover', 'number', 'info', 'masterInfo', 'connection'))  #55 (line in Coconut source)

class SentinelConnection(_coconut.NamedTuple("SentinelConnection", [("current", 'MVar[_Current]')])):  #68 (line in Coconut source)
    """
    newtype SentinelConnection
    -- interchangeable with a Connection, except that it's used with this
    --  module's runRedis
    """  #73 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('current',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        current: MVar[_Current]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (current,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('current',))  #68 (line in Coconut source)

@do  #76 (line in Coconut source)
@_coconut_lazy_annotated  #77 (line in Coconut source)
async def connect(info: SentinelConnectInfo) -> IO[SentinelConnection]:  #77 (line in Coconut source)
    """
    connect :: SentinelConnectInfo -> IO SentinelConnection
    -- throws NoSentinels if no sentinel knows where the master is. (Other
    --  settings are the same as for Database.Redis' connect)
    """  #82 (line in Coconut source)
    known, master = await _find_master(info)  #83 (line in Coconut source)
    conn = await _connect(master)  #84 (line in Coconut source)
    return (fmap)(SentinelConnection, newMVar(_Current(False, 0, known, master, conn)))  #85 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)

@do  #88 (line in Coconut source)
@_coconut_lazy_annotated  #89 (line in Coconut source)
async def runRedis(conn: SentinelConnection, redis: Redis[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #89 (line in Coconut source)
    """
    runRedis :: SentinelConnection -> Redis (Either Reply a) -> IO (Either Reply a)
    -- uses the current master. If the connection to it is lost, or it says that
    --  it's only a replica, the next runRedis asks the sentinels again
    """  #94 (line in Coconut source)
    used, number = await modifyMVar(conn.current, _checked)  #95 (line in Coconut source)
    failed = modifyMVar_(conn.current, _coconut_complex_partial(_to_check, {1: number}, 2, ()))  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _coconut_lambda_0(error: _coconut.typing.Union[ConnectionLostException, ConnectTimeout, OSError]):  #99 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(failed, throwIO(error))  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #97 (line in Coconut source)
            lambda: {"_coconut": lambda: _coconut, "ConnectionLostException": lambda: ConnectionLostException, "ConnectTimeout": lambda: ConnectTimeout, "OSError": lambda: OSError})  #99 (line in Coconut source)



    result = await (  #97 (line in Coconut source)
        (catch)(_run(used, redis), _coconut_lambda_0))  #98 (line in Coconut source)
    await when(_is_read_only(result), failed)  #102 (line in Coconut source)
    return pure(result)  #103 (line in Coconut source)



if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _is_read_only(result: T.Any) -> bool:  #106 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Error, 'Error', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut.isinstance(result, Left) and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Error)  #108 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(Error)(_coconut_case_item_0))[0]  #108 (line in Coconut source)
            return message.startswith(b"READONLY ")  #108 (line in Coconut source)
        return False  #109 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any', "return": 'bool'})  #106 (line in Coconut source)
    def _is_read_only(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #108 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #108 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #108 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Error, 'Error', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #108 (line in Coconut source)
                                _coconut_match_set_name_message = _coconut_match_temp_3[0]  #108 (line in Coconut source)
                                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                    _coconut_match_check_0 = True  #108 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #108 (line in Coconut source)
                                _coconut_match_check_0 = None  #108 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Error, 'Error', 1, ())  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                message = _coconut_match_set_name_message  #108 (line in Coconut source)

                return _coconut_tail_call_of(message.startswith)(b"READONLY ")  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return False  #109 (line in Coconut source)



        if not _coconut_match_check_0:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_read_only', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #106 (line in Coconut source)




@_coconut_tco  #112 (line in Coconut source)
def _to_check(current: _Current, number: int) -> IO[_Current]:  #112 (line in Coconut source)
    return _coconut_tail_call_of(pure)(  #112 (line in Coconut source)
        current._replace(checkFailover=True, number=number + 1) if current.number == number  #113 (line in Coconut source)
        else current)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_check)  #112 (line in Coconut source)


@do  #118 (line in Coconut source)
@_coconut_lazy_annotated  #119 (line in Coconut source)
async def _checked(current: _Current) -> IO[(_coconut.typing.Tuple[_Current, (_coconut.typing.Tuple[Connection, int])])]:  #119 (line in Coconut source)
    """The connection to use, after looking for the master again if that failed."""  #120 (line in Coconut source)
    if not current.checkFailover:  #121 (line in Coconut source)
        return pure((current, (current.connection, current.number)))  #122 (line in Coconut source)
    known, master = await _find_master(current.info)  #123 (line in Coconut source)
    same = master.connectAddr == current.masterInfo.connectAddr  #124 (line in Coconut source)
    used = current.connection if same else await _connect(master)  #125 (line in Coconut source)
    await when(not same, disconnect(current.connection))  #126 (line in Coconut source)
    number = current.number + 1  #127 (line in Coconut source)
    return pure((_Current(False, number, known, master, used), (used, number)))  #128 (line in Coconut source)



@do  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
async def _find_master(info: SentinelConnectInfo) -> IO[(_coconut.typing.Tuple[SentinelConnectInfo, ConnInfo])]:  #132 (line in Coconut source)
    """Where the master is, and the sentinels, with the one that knew it first."""  #133 (line in Coconut source)
    return _ask_sentinels(info, list(info.connectSentinels))  #134 (line in Coconut source)



@do  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
async def _ask_sentinels(  #138 (line in Coconut source)
    info: SentinelConnectInfo,  #139 (line in Coconut source)
    left: _coconut.typing.Sequence[_Sentinel]  #140 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[SentinelConnectInfo, ConnInfo])]:  #141 (line in Coconut source)
    _coconut_case_match_to_0 = left  #142 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #143 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #143 (line in Coconut source)
        _coconut_match_set_name_sentinel = _coconut.unmatched  #143 (line in Coconut source)
        _coconut_match_set_name_others = _coconut.unmatched  #143 (line in Coconut source)
        sentinel = _coconut.unmatched  #143 (line in Coconut source)
        others = _coconut.unmatched  #143 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #143 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.list(_coconut_case_match_to_0) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #143 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_4) >= 1:  #143 (line in Coconut source)
            _coconut_match_set_name_sentinel = _coconut_match_temp_4[0]  #143 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[1:]  #143 (line in Coconut source)
            _coconut_match_set_name_others = _coconut_match_temp_5  #143 (line in Coconut source)
            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
    if _coconut_case_match_check_0:  #143 (line in Coconut source)
        sentinel = _coconut_match_set_name_sentinel  #143 (line in Coconut source)
        others = _coconut_match_set_name_others  #143 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #143 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [sentinel, *others]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            assert left is not None  #143 (line in Coconut source)
        _coconut_case_match_to_1 = await _ask_sentinel(sentinel, info.connectMasterName)  #144 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_match_set_name_host = _coconut.unmatched  #145 (line in Coconut source)
            _coconut_match_set_name_port = _coconut.unmatched  #145 (line in Coconut source)
            host = _coconut.unmatched  #145 (line in Coconut source)
            port = _coconut.unmatched  #145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #145 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #145 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #145 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #145 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_7[0]  #145 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_7[1]  #145 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_1:  #145 (line in Coconut source)
            host = _coconut_match_set_name_host  #145 (line in Coconut source)
            port = _coconut_match_set_name_port  #145 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #145 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right([host, port])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
            first = [  #146 (line in Coconut source)
                sentinel, *(x for x in info.connectSentinels if x != sentinel)]  #147 (line in Coconut source)
            return pure((  #149 (line in Coconut source)
                info._replace(connectSentinels=first),  #150 (line in Coconut source)
                info.connectBaseInfo._replace(  #151 (line in Coconut source)
                    connectAddr=ConnectAddrHostPort(host, int(port)))))  #152 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #155 (line in Coconut source)
            return _ask_sentinels(info, others)  #156 (line in Coconut source)
    else:  #157 (line in Coconut source)
        return throwIO(NoSentinels(info.connectSentinels))  #158 (line in Coconut source)



@_coconut_tco  #161 (line in Coconut source)
def _ask_sentinel(sentinel: _Sentinel, master: ByteString) -> IO[Either[T.Any, _coconut.typing.Sequence[str]]]:  #161 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _coconut_lambda_1(error: _coconut.typing.Union[ConnectionLostException, ConnectTimeout, OSError]):  #171 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(error))  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #162 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "ConnectionLostException": lambda: ConnectionLostException, "ConnectTimeout": lambda: ConnectTimeout, "OSError": lambda: OSError})  #171 (line in Coconut source)



    return _coconut_tail_call_of((catch))(bracket(_connect(defaultConnectInfo._replace(connectAddr=ConnectAddrHostPort(*sentinel), connectMaxConnections=1)), disconnect, _coconut_complex_partial(_run, {1: sendRequest(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0], ["SENTINEL", "get-master-addr-by-name", master])}, 2, ())), _coconut_lambda_1)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask_sentinel)  #161 (line in Coconut source)


__all__ = [  #175 (line in Coconut source)
    "SentinelConnectInfo", "SentinelConnection", "RedisSentinelException", "NoSentinels",  #176 (line in Coconut source)
    "connect", "runRedis"]  #177 (line in Coconut source)
