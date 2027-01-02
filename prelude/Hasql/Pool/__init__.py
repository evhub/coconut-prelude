#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde6bb503

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Hasql/Pool/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Pool: connections for many threads (the hasql-pool package), which are
made as they're needed, up to as many as the configuration says, and made
again after they're lost.

    from prelude.Hasql import Pool
    from prelude.Hasql.Pool import Config

    pool = Pool.acquire(Config.settings([
        Config.size(10), Config.staticConnectionSettings(connectionString("dbname=app"))
    ]))

    # an IO of an Either of a UsageError and a result
    Pool.use(pool, session)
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



import threading as _threading  #17 (line in Coconut source)
import time as _time  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import unIO  #23 (line in Coconut source)
from prelude.base.masking import _start  # NOQA (private)  #24 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Control.Exception import mask  #26 (line in Coconut source)
from prelude.Control.Exception import mask_  #26 (line in Coconut source)
from prelude.Control.Exception import onException  #26 (line in Coconut source)
from prelude.Control.Exception import throwIO  #26 (line in Coconut source)
from prelude.Control.Exception import try_  #26 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #27 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #27 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #27 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #27 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #27 (line in Coconut source)
from prelude.Control.Monad.STM import stateTVar  #27 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryTakeTMVar  #30 (line in Coconut source)
from prelude.base.foldable import mapM_  #33 (line in Coconut source)
from prelude.Data.UUID import UUID  #34 (line in Coconut source)
from prelude.Data.UUID.V4 import nextRandom  #35 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import ConnectionBad  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import status  #36 (line in Coconut source)
from prelude.Hasql import Connection  #37 (line in Coconut source)
from prelude.Hasql import Session  #37 (line in Coconut source)
from prelude.Hasql.Errors import AcquireError  #38 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionUseError  #38 (line in Coconut source)
from prelude.Hasql.Errors import ScriptSessionError  #38 (line in Coconut source)
from prelude.Hasql.Errors import ServerError  #38 (line in Coconut source)
from prelude.Hasql.Errors import ServerStatementError  #38 (line in Coconut source)
from prelude.Hasql.Errors import SessionError  #38 (line in Coconut source)
from prelude.Hasql.Errors import StatementSessionError  #38 (line in Coconut source)
from prelude.Hasql.Errors import UseError  #38 (line in Coconut source)
import prelude.Hasql.Pool.Config as _Config  #48 (line in Coconut source)
from prelude.Hasql.Pool.Observation import AcquireErrorConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import AgingConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import ConnectingConnectionStatus  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import ConnectionStatus  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import ConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import EstablishedConnectionReadyForUseReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import ExceptionConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import IdlenessConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import InUseConnectionStatus  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import InitializationErrorTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import NetworkErrorConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import Observation  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import ReadyForUseConnectionStatus  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import ReleaseConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import SessionErrorConnectionTerminationReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import SessionFailedConnectionReadyForUseReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import SessionSucceededConnectionReadyForUseReason  #49 (line in Coconut source)
from prelude.Hasql.Pool.Observation import TerminatedConnectionStatus  #49 (line in Coconut source)
from prelude.System.Timeout import timeout  #69 (line in Coconut source)


class _coconut_union_UsageError(_coconut.union_base):  #72 (line in Coconut source)
    """
    data UsageError
        = ConnectionUsageError AcquireError
        | SessionUsageError UseError
        | AcquisitionTimeoutUsageError
    -- why there's no result: no connection could be made, the session failed,
    --  or every connection was used for too long
    """  #80 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ConnectionUsageError], _coconut.typing.Type[SessionUsageError], _coconut.typing.Type[AcquisitionTimeoutUsageError]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UsageError]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('ConnectionUsageError', 'SessionUsageError', 'AcquisitionTimeoutUsageError')  #72 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UsageError = _coconut.class_named(_coconut_py_str('UsageError'))(_coconut_union_UsageError)  #72 (line in Coconut source)
class ConnectionUsageError(_coconut_union_UsageError, _coconut.NamedTuple("ConnectionUsageError", [("err", 'AcquireError')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('err',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        err: AcquireError  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err',))  #81 (line in Coconut source)
class SessionUsageError(_coconut_union_UsageError, _coconut.NamedTuple("SessionUsageError", [("err", 'UseError')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('err',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        err: UseError  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (err,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('err',))  #82 (line in Coconut source)
class AcquisitionTimeoutUsageError(_coconut_union_UsageError, _coconut.collections.namedtuple("AcquisitionTimeoutUsageError", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    UsageError: _coconut.typing.TypeAlias = ConnectionUsageError | SessionUsageError | AcquisitionTimeoutUsageError  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_UsageError.__union_variants__ = (ConnectionUsageError, SessionUsageError, AcquisitionTimeoutUsageError)  #72 (line in Coconut source)
    _coconut_union_UsageError.__union__ = _coconut_union_UsageError  #72 (line in Coconut source)
    UsageError = _coconut_union_UsageError  #72 (line in Coconut source)

class _Entry(_coconut.NamedTuple("_Entry", [("connection", 'Connection.Connection'), ("made", 'float'), ("used", 'float'), ("name", 'UUID')])):  #86 (line in Coconut source)
    """A connection, and when it was made and last used."""  #87 (line in Coconut source)


    #: what's given to whoever waits: a connection, or room to make one
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('connection', 'made', 'used', 'name')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        connection: Connection.Connection  #86 (line in Coconut source)
        made: float  #86 (line in Coconut source)
        used: float  #86 (line in Coconut source)
        name: UUID  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (connection, made, used, name,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('connection', 'made', 'used', 'name'))  #86 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    _Given = _coconut.TypeAliasType("_Given", 'Maybe[_Entry]')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _Given = _coconut_type_alias('_Given', 'Maybe[_Entry]', _coconut.globals())  #91 (line in Coconut source)



class _State(_coconut.NamedTuple("_State", [("room", 'int'), ("idle", 'T.Tuple[_Entry, ...]'), ("waiting", 'T.Tuple[TMVar[(_coconut.typing.Tuple[int, _Given])], ...]'), ("release", 'int'), ("collector", '_coconut.typing.Optional[_threading.Timer]')])):  #94 (line in Coconut source)
    """
    How many more connections can be made, those that aren't used, from the
    next one on, whoever waits for one, how often the pool was released (what
    was given before then isn't used again), and the thread that closes old ones.
    """  #105 (line in Coconut source)


    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('room', 'idle', 'waiting', 'release', 'collector')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        room: int  #94 (line in Coconut source)
        idle: T.Tuple[_Entry, ...]  #94 (line in Coconut source)
        waiting: T.Tuple[TMVar[(_coconut.typing.Tuple[int, _Given])], ...]  #94 (line in Coconut source)
        release: int  #94 (line in Coconut source)
        collector: _coconut.typing.Optional[_threading.Timer]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (room, idle, waiting, release, collector,) = _coconut.data_field_getters(5)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    def __new__(cls,  #94 (line in Coconut source)
        room: int,  #95 (line in Coconut source)
        idle: T.Tuple[_Entry, ...]=(),  #96 (line in Coconut source)
        waiting: T.Tuple[TMVar[(_coconut.typing.Tuple[int, _Given])], ...]=(),  #97 (line in Coconut source)
        release: int=0,  #98 (line in Coconut source)
        collector: _coconut.typing.Optional[_threading.Timer]=None):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (room, idle, waiting, release, collector))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #94 (line in Coconut source)
        _field_defaults = {"idle": __new__.__defaults__[0], "waiting": __new__.__defaults__[1], "release": __new__.__defaults__[2], "collector": __new__.__defaults__[3]}  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('room', 'idle', 'waiting', 'release', 'collector'))  #94 (line in Coconut source)

class Pool(_coconut.NamedTuple("Pool", [("config", '_Config.Config'), ("state", 'TVar[_State]')])):  #108 (line in Coconut source)
    """
    data Pool
    """  #111 (line in Coconut source)


    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('config', 'state')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        config: _Config.Config  #108 (line in Coconut source)
        state: TVar[_State]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (config, state,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('config', 'state'))  #108 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def acquire(config: _Config.Config) -> IO[Pool]:  #114 (line in Coconut source)
    """
    acquire :: Config -> IO Pool
    -- a pool, without any connections yet. (As with Connection's, Haskell's
    --  has an adapter first)
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(newTVarIO(_State(config.size)).__fmap__)(_coconut_partial(Pool, config))  #120 (line in Coconut source)


# What a pool is doing, in STM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acquire)  #114 (line in Coconut source)


@do  #126 (line in Coconut source)
@_coconut_lazy_annotated  #127 (line in Coconut source)
async def _taken(  #127 (line in Coconut source)
    state: TVar[_State],  #128 (line in Coconut source)
    mine: TMVar[(_coconut.typing.Tuple[int, _Given])]  #129 (line in Coconut source)
    ) -> STM[Maybe[(_coconut.typing.Tuple[int, _Given])]]:  #130 (line in Coconut source)
    """What can be used at once, or Nothing, when mine is where it will be put."""  #131 (line in Coconut source)
    now = await readTVar(state)  #132 (line in Coconut source)
    given = (  #133 (line in Coconut source)
        nothing if now.waiting  #134 (line in Coconut source)
        else Just(Just(now.idle[0])) if now.idle  #135 (line in Coconut source)
        else Just(nothing) if now.room > 0  #136 (line in Coconut source)
        else nothing)  #137 (line in Coconut source)
    await writeTVar(state, (  #139 (line in Coconut source)
        now._replace(waiting=(*now.waiting, mine)) if not (isinstance)(given, Just)  #140 (line in Coconut source)
        else now._replace(idle=now.idle[1:]) if (isinstance)(given.x, Just)  #141 (line in Coconut source)
        else now._replace(room=now.room - 1)))  #142 (line in Coconut source)
    return pure(given.__fmap__(lambda x: (now.release, x)))  #144 (line in Coconut source)



@do  #147 (line in Coconut source)
@_coconut_lazy_annotated  #148 (line in Coconut source)
async def _give(pool: Pool, given: _Given) -> STM[bool]:  #148 (line in Coconut source)
    """Pass something on to whoever waits for it, or else keep it; whether it was passed on."""  #149 (line in Coconut source)
    now = await readTVar(pool.state)  #150 (line in Coconut source)
    if now.waiting:  #151 (line in Coconut source)
        await putTMVar(now.waiting[0], (now.release, given))  #152 (line in Coconut source)
        await writeTVar(pool.state, now._replace(waiting=now.waiting[1:]))  #153 (line in Coconut source)
        return pure(True)  #154 (line in Coconut source)
    await writeTVar(pool.state, (  #155 (line in Coconut source)
        now._replace(room=now.room + 1) if not (isinstance)(given, Just)  #156 (line in Coconut source)
        else now._replace(  #157 (line in Coconut source)
            idle=(given.x, *now.idle)  #158 (line in Coconut source)
        ) if pool.config.reuseOrder == _Config.LIFO()  #159 (line in Coconut source)
        else now._replace(idle=(*now.idle, given.x))))  #160 (line in Coconut source)
    return pure(False)  #162 (line in Coconut source)



@do  #165 (line in Coconut source)
@_coconut_lazy_annotated  #166 (line in Coconut source)
async def _gave_up(pool: Pool, mine: TMVar[(_coconut.typing.Tuple[int, _Given])]) -> STM[Maybe[(_coconut.typing.Tuple[int, _Given])]]:  #166 (line in Coconut source)
    """Stop waiting, unless something has just been given."""  #167 (line in Coconut source)
    now = await readTVar(pool.state)  #168 (line in Coconut source)
    await writeTVar(pool.state, now._replace(  #169 (line in Coconut source)
        waiting=tuple((x for x in now.waiting if x is not mine))))  #170 (line in Coconut source)
    return tryTakeTMVar(mine)  #172 (line in Coconut source)



@_coconut_tco  #175 (line in Coconut source)
def _room(pool: Pool) -> IO[T.Any]:  #175 (line in Coconut source)
    """Gives back the room that a connection had."""  #176 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_give(pool, nothing))  #177 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_room)  #175 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _observe(pool: Pool, entry: UUID, what: ConnectionStatus) -> IO[Unit]:  #183 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(pool.config.observationHandler(Observation(entry, what))), (lambda _: pure(())))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_observe)  #183 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _ended(pool: Pool, entry: _Entry, why: ConnectionTerminationReason) -> IO[Unit]:  #187 (line in Coconut source)
    """Closes a connection, and says so."""  #188 (line in Coconut source)
    return _coconut_tail_call_of((bind))(Connection.release(entry.connection),  #189 (line in Coconut source)
        (lambda _: _observe(pool, entry.name, TerminatedConnectionStatus(why))))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _closed(pool: Pool, entry: _Entry, why: ConnectionTerminationReason) -> IO[Unit]:  #194 (line in Coconut source)
    """Closes a connection, after which there's room for another one."""  #195 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(Connection.release(entry.connection), (lambda _: _room(pool))),  #196 (line in Coconut source)
        (lambda _: _observe(pool, entry.name, TerminatedConnectionStatus(why))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #194 (line in Coconut source)


@do  #201 (line in Coconut source)
@_coconut_lazy_annotated  #202 (line in Coconut source)
async def _established(pool: Pool) -> IO[Either[UsageError, _Entry]]:  #202 (line in Coconut source)
    """A new connection, in the room that there is for it."""  #203 (line in Coconut source)
    config = pool.config  #204 (line in Coconut source)
    settings = await config.connectionSettingsProvider  #205 (line in Coconut source)
    name = await nextRandom()  #206 (line in Coconut source)
    await _observe(pool, name, ConnectingConnectionStatus())  #207 (line in Coconut source)
    found = await Connection.acquire(settings)  #208 (line in Coconut source)
    if (isinstance)(found, Left):  #209 (line in Coconut source)
        await _observe(pool, name, TerminatedConnectionStatus(  #210 (line in Coconut source)
            AcquireErrorConnectionTerminationReason(found.x)))  #211 (line in Coconut source)
        return pure(Left(ConnectionUsageError(found.x)))  #213 (line in Coconut source)
    connection = found.x  #214 (line in Coconut source)
    now = _time.monotonic()  #215 (line in Coconut source)
    entry = _Entry(connection, now, now, name)  #216 (line in Coconut source)
    started = await (  #217 (line in Coconut source)
        (onException)(Connection.  #219 (line in Coconut source)
        use(connection, config.initSession),  #218 (line in Coconut source)
        Connection.release(connection)))  #219 (line in Coconut source)
    if (isinstance)(started, Left):  #221 (line in Coconut source)
        await _ended(pool, entry, _start_problem(started.x))  #222 (line in Coconut source)
        return pure(Left(SessionUsageError(started.x)))  #223 (line in Coconut source)
    await _observe(pool, name, ReadyForUseConnectionStatus(  #224 (line in Coconut source)
        EstablishedConnectionReadyForUseReason()))  #225 (line in Coconut source)
    return pure(Right(entry))  #227 (line in Coconut source)



@_coconut_tco  #230 (line in Coconut source)
def _start_problem(err: UseError) -> ConnectionTerminationReason:  #230 (line in Coconut source)
    if (isinstance)(err, ConnectionUseError):  #231 (line in Coconut source)
        return _coconut_tail_call_of(NetworkErrorConnectionTerminationReason)(err.err)  #231 (line in Coconut source)
    return _coconut_tail_call_of(InitializationErrorTerminationReason)(err.err)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_problem)  #230 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _too_old(  #236 (line in Coconut source)
    config: _Config.Config,  #237 (line in Coconut source)
    entry: _Entry,  #238 (line in Coconut source)
    now: float) -> _coconut.typing.Optional[ConnectionTerminationReason]:  #239 (line in Coconut source)
    if now > entry.made + config.agingTimeout:  #242 (line in Coconut source)
        return _coconut_tail_call_of(AgingConnectionTerminationReason)()  #242 (line in Coconut source)
    if now > entry.used + config.idlenessTimeout:  #243 (line in Coconut source)
        return _coconut_tail_call_of(IdlenessConnectionTerminationReason)()  #243 (line in Coconut source)
    return None  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_too_old)  #236 (line in Coconut source)


@do  #248 (line in Coconut source)
@_coconut_lazy_annotated  #249 (line in Coconut source)
async def _usable(pool: Pool, given: _Given) -> IO[Either[UsageError, _Entry]]:  #249 (line in Coconut source)
    """What was given, or a new connection, if that's too old, or only room for one."""  #250 (line in Coconut source)
    if not (isinstance)(given, Just):  #251 (line in Coconut source)
        return (onException)(_established(pool), _room(pool))  #252 (line in Coconut source)
    entry = given.x  #253 (line in Coconut source)
    why = _too_old(pool.config, entry, _time.monotonic())  #254 (line in Coconut source)
    if why is None:  #255 (line in Coconut source)
        return pure(Right(entry))  #256 (line in Coconut source)
    await ((onException)(_ended(pool, entry, why), _room(pool)))  #257 (line in Coconut source)
    return (onException)(_established(pool), _room(pool))  #258 (line in Coconut source)


# Using them:



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def use(pool: Pool, session: Session.Session[_coconut_typevar_A_0]) -> IO[Either[UsageError, _coconut_typevar_A_0]]:  #264 (line in Coconut source)
    """
    use :: Pool -> Session a -> IO (Either UsageError a)
    -- runs a session on one of the connections, waiting for one if need be
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: _use(pool, session, restore))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(use)  #264 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #273 (line in Coconut source)

@do  #272 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
async def _use(  #273 (line in Coconut source)
    pool: Pool,  #274 (line in Coconut source)
    session: Session.Session[_coconut_typevar_A_1],  #275 (line in Coconut source)
    restore: T.Any  #276 (line in Coconut source)
    ) -> IO[Either[UsageError, _coconut_typevar_A_1]]:  #277 (line in Coconut source)
    mine: TMVar[(_coconut.typing.Tuple[int, _Given])] = await newEmptyTMVarIO  #278 (line in Coconut source)
    at_once = await atomically(_taken(pool.state, mine))  #279 (line in Coconut source)
    given = await (pure(at_once) if (isinstance)(at_once, Just) else _waited(pool, mine))  #280 (line in Coconut source)
    if not (isinstance)(given, Just):  #281 (line in Coconut source)
        return pure(Left(AcquisitionTimeoutUsageError()))  #282 (line in Coconut source)
    release_, what = given.x  #283 (line in Coconut source)
    found = await _usable(pool, what)  #284 (line in Coconut source)
    if (isinstance)(found, Left):  #285 (line in Coconut source)
        await _room(pool)  #286 (line in Coconut source)
        return pure(Left(found.x))  #287 (line in Coconut source)
    return _with_entry(pool, release_, found.x, session, restore)  #288 (line in Coconut source)



@do  #291 (line in Coconut source)
@_coconut_lazy_annotated  #292 (line in Coconut source)
async def _waited(pool: Pool, mine: TMVar[(_coconut.typing.Tuple[int, _Given])]) -> IO[Maybe[(_coconut.typing.Tuple[int, _Given])]]:  #292 (line in Coconut source)
    given = await (  #293 (line in Coconut source)
        (onException)(  #295 (line in Coconut source)
        timeout(int(pool.config.acquisitionTimeout * 10**6), atomically(takeTMVar(mine))),  #294 (line in Coconut source)
        _abandoned(pool, mine)))  #295 (line in Coconut source)
    return pure(given) if (isinstance)(given, Just) else atomically(_gave_up(pool, mine))  #297 (line in Coconut source)



@_coconut_tco  #300 (line in Coconut source)
def _abandoned(pool: Pool, mine: TMVar[(_coconut.typing.Tuple[int, _Given])]) -> IO[T.Any]:  #300 (line in Coconut source)
    """Passes on whatever was given in the last moment."""  #301 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(_gave_up(pool, mine)),  #302 (line in Coconut source)
        (lambda given: _returned(pool, *given.x) if (isinstance)(given, Just) else pure(())))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abandoned)  #300 (line in Coconut source)


@do  #307 (line in Coconut source)
@_coconut_lazy_annotated  #308 (line in Coconut source)
async def _returned(pool: Pool, release_: int, given: _Given) -> IO[Unit]:  #308 (line in Coconut source)
    """Makes a connection, or the room for one, available again."""  #309 (line in Coconut source)
    if not (isinstance)(given, Just):  #310 (line in Coconut source)
        await _room(pool)  #311 (line in Coconut source)
        return pure(())  #312 (line in Coconut source)
    now = _time.monotonic()  #313 (line in Coconut source)
    entry = given.x._replace(used=now)  #314 (line in Coconut source)
    is_kept = await atomically(_kept(pool, release_, entry))  #315 (line in Coconut source)
    if not is_kept:  #316 (line in Coconut source)
        return _closed(pool, entry, ReleaseConnectionTerminationReason())  #317 (line in Coconut source)
    await ((bind)(atomically(_next_collector(pool, now)), _started))  #318 (line in Coconut source)
    return pure(())  #319 (line in Coconut source)



@do  #322 (line in Coconut source)
@_coconut_lazy_annotated  #323 (line in Coconut source)
async def _kept(pool: Pool, release_: int, entry: _Entry) -> STM[bool]:  #323 (line in Coconut source)
    """Keep a connection, unless the pool was released since it was given."""  #324 (line in Coconut source)
    now = await readTVar(pool.state)  #325 (line in Coconut source)
    if now.release != release_:  #326 (line in Coconut source)
        return pure(False)  #327 (line in Coconut source)
    await _give(pool, Just(entry))  #328 (line in Coconut source)
    return pure(True)  #329 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #333 (line in Coconut source)

@do  #332 (line in Coconut source)
@_coconut_lazy_annotated  #333 (line in Coconut source)
async def _with_entry(  #333 (line in Coconut source)
    pool: Pool,  #334 (line in Coconut source)
    release_: int,  #335 (line in Coconut source)
    entry: _Entry,  #336 (line in Coconut source)
    session: Session.Session[_coconut_typevar_A_2],  #337 (line in Coconut source)
    restore: T.Any  #338 (line in Coconut source)
    ) -> IO[Either[UsageError, _coconut_typevar_A_2]]:  #339 (line in Coconut source)
    returned = _returned(pool, release_, Just(entry))  #340 (line in Coconut source)
    await _observe(pool, entry.name, InUseConnectionStatus())  #341 (line in Coconut source)
    result = await try_(  #342 (line in Coconut source)
        restore(Connection.use(entry.connection, session)), BaseException)  #343 (line in Coconut source)
    _coconut_case_match_to_0 = result  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #346 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #346 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #346 (line in Coconut source)
    if TYPE_CHECKING:  #346 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #346 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut.unmatched  #346 (line in Coconut source)
        exc = _coconut.unmatched  #346 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #346 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #346 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_2[0]  #346 (line in Coconut source)
            _coconut_case_match_check_0 = True  #346 (line in Coconut source)
    if _coconut_case_match_check_0:  #346 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #346 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #346 (line in Coconut source)
        await _closed(pool, entry, ExceptionConnectionTerminationReason(str(exc)))  #347 (line in Coconut source)
        return throwIO(exc)  #348 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #349 (line in Coconut source)
        if not TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #349 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #349 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #349 (line in Coconut source)
                _coconut_match_set_name_lost = _coconut.unmatched  #349 (line in Coconut source)
                err = _coconut.unmatched  #349 (line in Coconut source)
                lost = _coconut.unmatched  #349 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #349 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #349 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0[0]  #349 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #349 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #349 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_1[0]  #349 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_1[0]  #349 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, ConnectionUseError if TYPE_CHECKING or _coconut_type(ConnectionUseError) is _coconut_type else _coconut_checkable(ConnectionUseError)):  #349 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ConnectionUseError, 'ConnectionUseError', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #349 (line in Coconut source)
                                    _coconut_match_set_name_lost = _coconut_match_temp_5[0]  #349 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #349 (line in Coconut source)
            if _coconut_case_match_check_0:  #349 (line in Coconut source)
                err = _coconut_match_set_name_err  #349 (line in Coconut source)
                lost = _coconut_match_set_name_lost  #349 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                assert (_coconut.isinstance(err, ConnectionUseError))  #349 (line in Coconut source)
            await _closed(pool, entry, NetworkErrorConnectionTerminationReason(lost))  #350 (line in Coconut source)
            return pure(Left(SessionUsageError(err)))  #351 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #352 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #352 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #352 (line in Coconut source)
                err = _coconut.unmatched  #352 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #352 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #352 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #352 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #352 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_7 or _coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #352 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #352 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #352 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_8[0]  #352 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #352 (line in Coconut source)
            if _coconut_case_match_check_0:  #352 (line in Coconut source)
                err = _coconut_match_set_name_err  #352 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #352 (line in Coconut source)
            failed = err.err  #353 (line in Coconut source)
            if _is_discarded(failed) or await _is_lost(entry.connection):  #354 (line in Coconut source)
                await _closed(  #355 (line in Coconut source)
                    pool, entry, SessionErrorConnectionTerminationReason(failed))  #356 (line in Coconut source)
            else:  #358 (line in Coconut source)
                await returned  #359 (line in Coconut source)
                await _observe(pool, entry.name, ReadyForUseConnectionStatus(  #360 (line in Coconut source)
                    SessionFailedConnectionReadyForUseReason(failed)))  #361 (line in Coconut source)
            return pure(Left(SessionUsageError(err)))  #363 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #364 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #364 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #364 (line in Coconut source)
                found = _coconut.unmatched  #364 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #364 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #364 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #364 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_9[0]  #364 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #364 (line in Coconut source)
            if _coconut_case_match_check_0:  #364 (line in Coconut source)
                found = _coconut_match_set_name_found  #364 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #364 (line in Coconut source)
            await returned  #365 (line in Coconut source)
            await _observe(pool, entry.name, ReadyForUseConnectionStatus(  #366 (line in Coconut source)
                SessionSucceededConnectionReadyForUseReason()))  #367 (line in Coconut source)
            return pure(Right(found.x))  #369 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #345 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #345 (line in Coconut source)
                _coconut.match_already_handled()  #345 (line in Coconut source)
            else:  #345 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #345 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #345 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #345 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _is_lost(connection: Connection.Connection) -> IO[bool]:  #372 (line in Coconut source)
    return _coconut_tail_call_of((bind))(Connection.use(connection, Session.onLibpqConnection(  #373 (line in Coconut source)
        lambda conn: (bind)(status(conn),  #374 (line in Coconut source)
            (lambda found: pure((Right(found == ConnectionBad()), conn)))))),  #375 (line in Coconut source)
        (lambda found: pure(found.x if (isinstance)(found, Right) else True)))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_lost)  #372 (line in Coconut source)


if TYPE_CHECKING:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    def _is_discarded(err: SessionError) -> bool:  #380 (line in Coconut source)
        """Whether a connection shouldn't be used any more after an error."""  #380 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ScriptSessionError, 'ScriptSessionError', 2)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, StatementSessionError, 'StatementSessionError', 6)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ServerStatementError, 'ServerStatementError', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        if _coconut.isinstance(err, ScriptSessionError):  #383 (line in Coconut source)
            _coconut_case_err_0 = _coconut.data_fields_tuple(_coconut.fields_of(ScriptSessionError)(err))[1]  #383 (line in Coconut source)
            return _spoils(_coconut_case_err_0)  #383 (line in Coconut source)
        if _coconut.isinstance(err, StatementSessionError) and _coconut.bool():  #384 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(StatementSessionError)(err))[5]  #384 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ServerStatementError)  #384 (line in Coconut source)
            _coconut_case_err_1 = _coconut.data_fields_tuple(_coconut.fields_of(ServerStatementError)(_coconut_case_item_0))[0]  #384 (line in Coconut source)
            return _spoils(_coconut_case_err_1)  #384 (line in Coconut source)
        return False  #385 (line in Coconut source)


#: a cached plan that isn't right any more, prepared statements that are gone
#: or there already, a transaction that's still open after it failed, …
else:  #380 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'SessionError', "return": 'bool'})  #380 (line in Coconut source)
    def _is_discarded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #380 (line in Coconut source)
        """Whether a connection shouldn't be used any more after an error."""  #380 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #380 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #380 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #380 (line in Coconut source)
        if not _coconut_match_check_0:  #383 (line in Coconut source)
            if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ScriptSessionError if TYPE_CHECKING or _coconut_type(ScriptSessionError) is _coconut_type else _coconut_checkable(ScriptSessionError)):  #383 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ScriptSessionError, 'ScriptSessionError', 2)  # type: _coconut_matched_fields  #383 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_11[1]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_0 = True  #383 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #383 (line in Coconut source)
                        _coconut_match_check_0 = None  #383 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, ScriptSessionError, 'ScriptSessionError', 2, ())  #383 (line in Coconut source)
            if _coconut_match_check_0:  #383 (line in Coconut source)
                err = _coconut_match_set_name_err  #383 (line in Coconut source)

                return _coconut_tail_call_of(_spoils)(err)  #383 (line in Coconut source)

        if not _coconut_match_check_0:  #384 (line in Coconut source)
            if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, StatementSessionError if TYPE_CHECKING or _coconut_type(StatementSessionError) is _coconut_type else _coconut_checkable(StatementSessionError)):  #384 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, StatementSessionError, 'StatementSessionError', 6)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #384 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[5]  #384 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, ServerStatementError if TYPE_CHECKING or _coconut_type(ServerStatementError) is _coconut_type else _coconut_checkable(ServerStatementError)):  #384 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ServerStatementError, 'ServerStatementError', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #384 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_15[0]  #384 (line in Coconut source)
                                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                                    _coconut_match_check_0 = True  #384 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #384 (line in Coconut source)
                                _coconut_match_check_0 = None  #384 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_14, ServerStatementError, 'ServerStatementError', 1, ())  #384 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #384 (line in Coconut source)
                        _coconut_match_check_0 = None  #384 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, StatementSessionError, 'StatementSessionError', 6, ())  #384 (line in Coconut source)
            if _coconut_match_check_0:  #384 (line in Coconut source)
                err = _coconut_match_set_name_err  #384 (line in Coconut source)

                return _coconut_tail_call_of(_spoils)(err)  #384 (line in Coconut source)

        if not _coconut_match_check_0:  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_0 = True  #385 (line in Coconut source)
            if _coconut_match_check_0:  #385 (line in Coconut source)

                return False  #385 (line in Coconut source)





        if not _coconut_match_check_0:  #380 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_discarded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #380 (line in Coconut source)




_SPOILING = _coconut.frozenset(["XX000", "0A000", "26000", "42P05", "25P02", "40003"])  #390 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _spoils(err: ServerError) -> bool:  #393 (line in Coconut source)
    if err.code in _SPOILING:  #394 (line in Coconut source)
        return True  #394 (line in Coconut source)
    return _coconut_tail_call_of(err.code.startswith)(("08", "57P"))  #394 (line in Coconut source)


# Closing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spoils)  #393 (line in Coconut source)


@do  #400 (line in Coconut source)
@_coconut_lazy_annotated  #401 (line in Coconut source)
async def release(pool: Pool) -> IO[Unit]:  #401 (line in Coconut source)
    """
    release :: Pool -> IO ()
    -- closes every connection: those that aren't used now, and the others once
    --  they aren't. The pool can go on being used, with new ones
    """  #406 (line in Coconut source)
    return mask_((bind)(  #407 (line in Coconut source)
        atomically(stateTVar(pool.state, lambda now: (  #408 (line in Coconut source)
            now, now._replace(idle=(), release=now.release + 1, collector=None)))),  #409 (line in Coconut source)
            (lambda before: ((bind)((bind)(  #411 (line in Coconut source)
                mapM_(  #412 (line in Coconut source)
                    _coconut_complex_partial(_closed, {0: pool, 2: ReleaseConnectionTerminationReason()}, 3, ()), before.idle),  #413 (line in Coconut source)
                    (lambda _: IO(  #415 (line in Coconut source)
                        lambda: before.collector.cancel() if before.collector else None))),  #416 (line in Coconut source)
                (lambda _: pure(())))))))  #418 (line in Coconut source)


# (as in Data.Pool, a thread that closes old connections is only there while
# there are any that could get too old)



@do  #428 (line in Coconut source)
@_coconut_lazy_annotated  #429 (line in Coconut source)
async def _next_collector(pool: Pool, now: float) -> STM[_coconut.typing.Optional[_threading.Timer]]:  #429 (line in Coconut source)
    """The thread that will close the next connection that gets too old, if there's none yet."""  #430 (line in Coconut source)
    state = await readTVar(pool.state)  #431 (line in Coconut source)
    if state.collector is not None or not state.idle:  #432 (line in Coconut source)
        return pure(None)  #433 (line in Coconut source)
    config = pool.config  #434 (line in Coconut source)
    due = min(  #435 (line in Coconut source)
        (min(entry.made + config.agingTimeout, entry.used + config.idlenessTimeout)  #436 (line in Coconut source)
        for entry in state.idle))  #437 (line in Coconut source)
    timer = _threading.Timer(max(due - now, 0) + 0.01, _coconut_partial(_collect, pool))  #439 (line in Coconut source)
    timer.daemon = True  # NOQA (configuring the timer thread)  #440 (line in Coconut source)
    timer.name = "hasql-pool: collector"  # NOQA (configuring the timer thread)  #441 (line in Coconut source)
    await writeTVar(pool.state, state._replace(collector=timer))  #442 (line in Coconut source)
    return pure(timer)  #443 (line in Coconut source)



@_coconut_tco  #446 (line in Coconut source)
def _started(timer: _coconut.typing.Optional[_threading.Timer]) -> IO[Unit]:  #446 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := (_start(timer) if timer is not None else None)) is None else __coconut_none_coalesce_0__))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_started)  #446 (line in Coconut source)


def _collect(pool: Pool) -> None:  #450 (line in Coconut source)
    unIO(mask_(_collected(pool)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #450 (line in Coconut source)


@do  #454 (line in Coconut source)
@_coconut_lazy_annotated  #455 (line in Coconut source)
async def _collected(pool: Pool) -> IO[Unit]:  #455 (line in Coconut source)
    now = _time.monotonic()  #456 (line in Coconut source)
    me = _threading.current_thread()  #457 (line in Coconut source)
    old = await atomically(  #458 (line in Coconut source)
        stateTVar(pool.state, lambda state: _without_old(pool, me, now, state)))  #459 (line in Coconut source)
    if TYPE_CHECKING:  #461 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_closed(pool, entry, why)) for [entry, why] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #461 (line in Coconut source)
    else:  #461 (line in Coconut source)
        @_coconut_tco  #461 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #461 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_set_name_entry = _coconut.unmatched  #461 (line in Coconut source)
                _coconut_match_set_name_why = _coconut.unmatched  #461 (line in Coconut source)
                entry = _coconut.unmatched  #461 (line in Coconut source)
                why = _coconut.unmatched  #461 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #461 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #461 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #461 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entry, why))', _coconut_match_args, _coconut_match_kwargs)  #461 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #461 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #461 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entry, why))', _coconut_match_args, _coconut_match_kwargs)  #461 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_16[0]  #461 (line in Coconut source)
            _coconut_match_set_name_why = _coconut_match_temp_16[1]  #461 (line in Coconut source)
            if _coconut_match_kwargs:  #461 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((entry, why))', _coconut_match_args, _coconut_match_kwargs)  #461 (line in Coconut source)
            entry = _coconut_match_set_name_entry  #461 (line in Coconut source)
            why = _coconut_match_set_name_why  #461 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #461 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((entry, why))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #461 (line in Coconut source)
            return _coconut_tail_call_of(_closed)(pool, entry, why)  #461 (line in Coconut source)

    await mapM_((((lambda _coconut_lambda_arg_0: ([(_closed(pool, entry, why)) for [entry, why] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), old)  #461 (line in Coconut source)
    return (bind)(atomically(_next_collector(pool, now)), _started)  #462 (line in Coconut source)



def _without_old(  #465 (line in Coconut source)
    pool: Pool,  #466 (line in Coconut source)
    me: _threading.Thread,  #467 (line in Coconut source)
    now: float,  #468 (line in Coconut source)
    state: _State) -> (  #469 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[(_coconut.typing.Tuple[_Entry, ConnectionTerminationReason])], _State]):  #470 (line in Coconut source)
    """Which connections are too old, and the rest."""  #471 (line in Coconut source)
    if state.collector is not me:  #472 (line in Coconut source)
        # (the pool has been released)
        return ((), state)  #474 (line in Coconut source)
    found = [(entry, _too_old(pool.config, entry, now)) for entry in state.idle]  #475 (line in Coconut source)
    return (  #476 (line in Coconut source)
        [(entry, why) for entry, why in found if why is not None],  #477 (line in Coconut source)
        state._replace(  #478 (line in Coconut source)
            idle=tuple((entry for entry, why in found if why is None)), collector=None))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_old)  #465 (line in Coconut source)


__all__ = [  #484 (line in Coconut source)
    "Pool",  #485 (line in Coconut source)
    "acquire",  #486 (line in Coconut source)
    "use",  #487 (line in Coconut source)
    "release",  #488 (line in Coconut source)
    "UsageError",  #489 (line in Coconut source)
    "ConnectionUsageError",  #490 (line in Coconut source)
    "SessionUsageError",  #491 (line in Coconut source)
    "AcquisitionTimeoutUsageError"]  #492 (line in Coconut source)
