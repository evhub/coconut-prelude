#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xabb1e993

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Extras/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Extras (the distributed-process-extras package):
addresses of processes that aren't IDs, and more ways to start and watch them.

An address is a ProcessId, a name on this node, or a (NodeId, name). A type of
your own is one too if it defines __resolve__, which gives a
Process[Maybe[ProcessId]].
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #16 (line in Coconut source)
from prelude.Control.Concurrent import throwTo  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import bracket  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import Closure  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import die  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import DidSpawn  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedNormal  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedReason  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import exit  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import expect  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import finally_  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import getProcessInfo  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import kill  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import liftIO  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import link  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import Match  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import matchChan  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor as monitorPid  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import monitorNode  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import MonitorRef  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import newChan  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import NodeId  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import NodeMonitorNotification  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import nsend  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import nsendRemote  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessLinkException  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessRegistrationException  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import register  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import sendChan  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnAsync  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import unmonitor  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import whereis  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import WhereIsReply  #17 (line in Coconut source)
from prelude.Control.Distributed.Process import whereisRemoteAsync  #17 (line in Coconut source)
from prelude.Control.Monad.Catch import catchIf  #59 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkClosure  #60 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import remotable  #60 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import seqCP  #60 (line in Coconut source)
from prelude.typevars import TypeForm  #61 (line in Coconut source)


# Reasons:


class _coconut_union_ExitReason(_coconut.union_base):  #67 (line in Coconut source)
    """
    data ExitReason = ExitNormal | ExitShutdown | ExitOther String
    """  #70 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ExitNormal], _coconut.typing.Type[ExitShutdown], _coconut.typing.Type[ExitOther]], ...]]'  #67 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExitReason]]'  #67 (line in Coconut source)
    else:  #67 (line in Coconut source)
        _coconut_union_variants = ('ExitNormal', 'ExitShutdown', 'ExitOther')  #67 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExitReason = _coconut.class_named(_coconut_py_str('ExitReason'))(_coconut_union_ExitReason)  #67 (line in Coconut source)
class ExitNormal(_coconut_union_ExitReason, _coconut.collections.namedtuple("ExitNormal", ()), _coconut.union_variant):  #71 (line in Coconut source)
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

class ExitShutdown(_coconut_union_ExitReason, _coconut.collections.namedtuple("ExitShutdown", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class ExitOther(_coconut_union_ExitReason, _coconut.NamedTuple("ExitOther", [("reason", 'str')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('reason',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        reason: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #73 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    ExitReason: _coconut.typing.TypeAlias = ExitNormal | ExitShutdown | ExitOther  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _coconut_union_ExitReason.__union_variants__ = (ExitNormal, ExitShutdown, ExitOther)  #67 (line in Coconut source)
    _coconut_union_ExitReason.__union__ = _coconut_union_ExitReason  #67 (line in Coconut source)
    ExitReason = _coconut_union_ExitReason  #67 (line in Coconut source)

class Shutdown(_coconut.collections.namedtuple("Shutdown", ())):  #76 (line in Coconut source)
    """
    data Shutdown = Shutdown
    -- asks a server to stop
    """  #80 (line in Coconut source)


    # Addresses:


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class _coconut_union_Recipient(_coconut.union_base):  #86 (line in Coconut source)
    """
    data Recipient = Pid ProcessId | Registered String | RemoteRegistered String NodeId
    """  #89 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Pid], _coconut.typing.Type[Registered], _coconut.typing.Type[RemoteRegistered]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Recipient]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('Pid', 'Registered', 'RemoteRegistered')  #86 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Recipient = _coconut.class_named(_coconut_py_str('Recipient'))(_coconut_union_Recipient)  #86 (line in Coconut source)
class Pid(_coconut_union_Recipient, _coconut.NamedTuple("Pid", [("pid", 'ProcessId')]), _coconut.union_variant):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('pid',)  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        pid: ProcessId  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #90 (line in Coconut source)
class Registered(_coconut_union_Recipient, _coconut.NamedTuple("Registered", [("name", 'str')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('name',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        name: str  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #91 (line in Coconut source)
class RemoteRegistered(_coconut_union_Recipient, _coconut.NamedTuple("RemoteRegistered", [("name", 'str'), ("node", 'NodeId')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('name', 'node')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        name: str  #92 (line in Coconut source)
        node: NodeId  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, node,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'node'))  #92 (line in Coconut source)


#: class (Resolvable a, Routable a) => Addressable a
if TYPE_CHECKING:  #86 (line in Coconut source)
    Recipient: _coconut.typing.TypeAlias = Pid | Registered | RemoteRegistered  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_Recipient.__union_variants__ = (Pid, Registered, RemoteRegistered)  #86 (line in Coconut source)
    _coconut_union_Recipient.__union__ = _coconut_union_Recipient  #86 (line in Coconut source)
    Recipient = _coconut_union_Recipient  #86 (line in Coconut source)

if TYPE_CHECKING:  #96 (line in Coconut source)
    Addressable = _coconut.TypeAliasType("Addressable", '_coconut.typing.Union[ProcessId, str, (_coconut.typing.Tuple[NodeId, str]), Recipient]')  # type: _coconut.typing.TypeAlias  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    Addressable = _coconut_type_alias('Addressable', '_coconut.typing.Union[ProcessId, str, (_coconut.typing.Tuple[NodeId, str]), Recipient]', _coconut.globals())  #96 (line in Coconut source)



if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def resolve(address: T.Any) -> Process[Maybe[ProcessId]]:  #99 (line in Coconut source)
        """
    resolve :: Resolvable a => a -> Process (Maybe ProcessId)
    """  #99 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(ProcessId, _coconut.typing.cast(ProcessId, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #104 (line in Coconut source)
        if _coconut.is_instance(address, _coconut_case_instance_0):  #104 (line in Coconut source)
            _coconut_case_pid_0 = address  #104 (line in Coconut source)
            return Process.__pure__(Just(_coconut_case_pid_0))  #104 (line in Coconut source)
        if _coconut.isinstance(address, str):  #105 (line in Coconut source)
            _coconut_case_name_0 = address  #105 (line in Coconut source)
            return whereis(_coconut_case_name_0)  #105 (line in Coconut source)
        if _coconut.isinstance(address, Pid):  #106 (line in Coconut source)
            _coconut_case_pid_1 = address.pid  #106 (line in Coconut source)
            return Process.__pure__(Just(_coconut_case_pid_1))  #106 (line in Coconut source)
        if _coconut.isinstance(address, Registered):  #107 (line in Coconut source)
            _coconut_case_name_1 = address.name  #107 (line in Coconut source)
            return whereis(_coconut_case_name_1)  #107 (line in Coconut source)
        if _coconut.isinstance(address, RemoteRegistered):  #108 (line in Coconut source)
            _coconut_case_name_2 = address.name  #108 (line in Coconut source)
            _coconut_case_nid_0 = address.node  #108 (line in Coconut source)
            return whereisRemote(_coconut_case_nid_0, _coconut_case_name_2)  #108 (line in Coconut source)
        _coconut_case_x_0 = address  #109 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__resolve__"):  #109 (line in Coconut source)
            return method(_coconut_case_x_0, "__resolve__")()  #109 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((address,)))  #110 (line in Coconut source)
        if _coconut.isinstance(address, _coconut.abc.Sequence) and not _coconut.isinstance(address, (_coconut.str, _coconut.bytes)) and _coconut.len(address) == 2:  #110 (line in Coconut source)
            _coconut_case_nid_1 = _coconut_case_name_3 = _coconut_sentinel  #110 (line in Coconut source)
            return whereisRemote(_coconut_case_nid_1, _coconut_case_name_3)  #110 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #111 (line in Coconut source)
        return error(f"resolve: {_coconut_case_x_1!r} isn't an address")  #111 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'T.Any', "return": 'Process[Maybe[ProcessId]]'})  #99 (line in Coconut source)
    def resolve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    resolve :: Resolvable a => a -> Process (Maybe ProcessId)
    """  #99 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pid" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pid")  #104 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ProcessId):  #104 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_temp_0  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #104 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(Just(pid))  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #105 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #105 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                name = _coconut_match_set_name_name  #105 (line in Coconut source)

                return _coconut_tail_call_of(whereis)(name)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Pid):  #106 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Pid and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Pid, 'Pid', 1)  #106 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_pid = _coconut_match_temp_3[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #106 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(Just(pid))  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Registered):  #107 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Registered and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Registered, 'Registered', 1)  #107 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                name = _coconut_match_set_name_name  #107 (line in Coconut source)

                return _coconut_tail_call_of(whereis)(name)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RemoteRegistered):  #108 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is RemoteRegistered and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, RemoteRegistered, 'RemoteRegistered', 2)  #108 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_nid = _coconut_match_temp_7[1]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                name = _coconut_match_set_name_name  #108 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #108 (line in Coconut source)

                return _coconut_tail_call_of(whereisRemote)(nid, name)  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)
                if (defines)(x, "__resolve__"):  #109 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__resolve__"))()  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #110 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #110 (line in Coconut source)
                    _coconut_match_set_name_nid = _coconut_match_temp_9[0]  #110 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_9[1]  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #110 (line in Coconut source)
                name = _coconut_match_set_name_name  #110 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((nid, name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return _coconut_tail_call_of(whereisRemote)(nid, name)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"resolve: {x!r} isn't an address")  #111 (line in Coconut source)



        if _coconut_match_check_0 is False:  #99 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resolve', _coconut_match_args, _coconut_match_kwargs)  #99 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def sendTo(address: T.Any, msg: T.Any) -> Process[Unit]:  #114 (line in Coconut source)
        """
    sendTo :: (Serializable m, Routable a) => a -> m -> Process ()
    -- ends this process if there's no such address, except that nothing says
    --  whether a name on another node is taken
    """  #114 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(ProcessId, _coconut.typing.cast(ProcessId, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(address, _coconut_case_instance_1):  #121 (line in Coconut source)
            _coconut_case_pid_2 = address  #121 (line in Coconut source)
            return send(_coconut_case_pid_2, msg)  #121 (line in Coconut source)
        if _coconut.isinstance(address, str):  #122 (line in Coconut source)
            _coconut_case_name_4 = address  #122 (line in Coconut source)
            return nsend(_coconut_case_name_4, msg)  #122 (line in Coconut source)
        if _coconut.isinstance(address, Pid):  #123 (line in Coconut source)
            _coconut_case_pid_3 = address.pid  #123 (line in Coconut source)
            return send(_coconut_case_pid_3, msg)  #123 (line in Coconut source)
        if _coconut.isinstance(address, Registered):  #124 (line in Coconut source)
            _coconut_case_name_5 = address.name  #124 (line in Coconut source)
            return nsend(_coconut_case_name_5, msg)  #124 (line in Coconut source)
        if _coconut.isinstance(address, RemoteRegistered):  #125 (line in Coconut source)
            _coconut_case_name_6 = address.name  #125 (line in Coconut source)
            _coconut_case_nid_2 = address.node  #125 (line in Coconut source)
            return nsendRemote(_coconut_case_nid_2, _coconut_case_name_6, msg)  #125 (line in Coconut source)
        _coconut_case_x_2 = address  #126 (line in Coconut source)
        _coconut_case_msg_0 = msg  #126 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__resolve__"):  #126 (line in Coconut source)
            return resolveOrDie(_coconut_case_x_2, "sendTo:").__bind__(  #126 (line in Coconut source)
                _coconut_complex_partial(send, {1: _coconut_case_msg_0}, 2, ()))  #127 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((address,)))  #129 (line in Coconut source)
        if _coconut.isinstance(address, _coconut.abc.Sequence) and not _coconut.isinstance(address, (_coconut.str, _coconut.bytes)) and _coconut.len(address) == 2:  #129 (line in Coconut source)
            _coconut_case_nid_3 = _coconut_case_name_7 = _coconut_sentinel  #129 (line in Coconut source)
            return nsendRemote(_coconut_case_nid_3, _coconut_case_name_7, msg)  #129 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #130 (line in Coconut source)
        return error(f"sendTo: {_coconut_case_x_3!r} isn't an address")  #130 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('1 address, msg', {"address": 'T.Any', "msg": 'T.Any', "return": 'Process[Unit]'})  #114 (line in Coconut source)
    def sendTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    sendTo :: (Serializable m, Routable a) => a -> m -> Process ()
    -- ends this process if there's no such address, except that nothing says
    --  whether a name on another node is taken
    """  #114 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pid")  #121 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #121 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, ProcessId):  #121 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_temp_11  #121 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_12  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #121 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #121 (line in Coconut source)

                return _coconut_tail_call_of(send)(pid, msg)  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #122 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #122 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, str):  #122 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #122 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_14  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                name = _coconut_match_set_name_name  #122 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #122 (line in Coconut source)

                return _coconut_tail_call_of(nsend)(name, msg)  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Pid):  #123 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Pid and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Pid, 'Pid', 1)  #123 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_16  #123 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_pid = _coconut_match_temp_17[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #123 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #123 (line in Coconut source)

                return _coconut_tail_call_of(send)(pid, msg)  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Registered):  #124 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Registered and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Registered, 'Registered', 1)  #124 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_19  #124 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                name = _coconut_match_set_name_name  #124 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #124 (line in Coconut source)

                return _coconut_tail_call_of(nsend)(name, msg)  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, RemoteRegistered):  #125 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is RemoteRegistered and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, RemoteRegistered, 'RemoteRegistered', 2)  #125 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_22  #125 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_nid = _coconut_match_temp_23[1]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                name = _coconut_match_set_name_name  #125 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #125 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #125 (line in Coconut source)

                return _coconut_tail_call_of(nsendRemote)(nid, name, msg)  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #126 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #126 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_25  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                x = _coconut_match_set_name_x  #126 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #126 (line in Coconut source)
                if (defines)(x, "__resolve__"):  #126 (line in Coconut source)

                    return _coconut_tail_call_of(resolveOrDie(x, "sendTo:").__bind__)(_coconut_complex_partial(  #126 (line in Coconut source)
                        send, {1: msg}, 2, ()))  #127 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_1 = False  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("msg" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("msg")  #129 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2):  #129 (line in Coconut source)
                    _coconut_match_set_name_nid = _coconut_match_temp_26[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_26[1]  #129 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_27  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #129 (line in Coconut source)
                name = _coconut_match_set_name_name  #129 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #129 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((nid, name), msg)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                return _coconut_tail_call_of(nsendRemote)(nid, name, msg)  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"sendTo: {x!r} isn't an address")  #130 (line in Coconut source)



        if _coconut_match_check_1 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sendTo', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




@_coconut_tco  #133 (line in Coconut source)
def deliver(msg: T.Any, address: T.Any) -> Process[Unit]:  #133 (line in Coconut source)
    """
    deliver :: (Addressable a, Serializable m) => m -> a -> Process ()
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(sendTo)(address, msg)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deliver)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def resolveOrDie(address: T.Any, message: str) -> Process[ProcessId]:  #140 (line in Coconut source)
    """
    resolveOrDie :: Resolvable a => a -> String -> Process ProcessId
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(resolve(address).__bind__)(  #144 (line in Coconut source)
        lambda found: pure(found.x) if (isinstance)(found, Just) else (  #145 (line in Coconut source)
            die(ExitOther(f"{message} there's no process at {address}"))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolveOrDie)  #140 (line in Coconut source)


@do  #151 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
async def whereisRemote(nid: NodeId, name: str) -> Process[Maybe[ProcessId]]:  #152 (line in Coconut source)
    """
    whereisRemote :: NodeId -> String -> Process (Maybe ProcessId)
    """  #155 (line in Coconut source)
    ref = await monitorNode(nid)  #156 (line in Coconut source)
    await whereisRemoteAsync(nid, name)  #157 (line in Coconut source)
    found = await receiveWait([  #158 (line in Coconut source)
        matchIf(NodeMonitorNotification, lambda gone: gone.ref == ref, lambda _: pure(nothing)),  #159 (line in Coconut source)
        matchIf(WhereIsReply, lambda reply: reply.label == name, lambda reply: pure(reply.pid))])  #160 (line in Coconut source)
    await unmonitor(ref)  #162 (line in Coconut source)
    return pure(found)  #163 (line in Coconut source)



@_coconut_tco  #166 (line in Coconut source)
def _if_there(func: _coconut.typing.Callable[[ProcessId], Process[Unit]], address: T.Any) -> Process[Unit]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(resolve(address).__bind__)(  #167 (line in Coconut source)
        lambda found: func(found.x) if (isinstance)(found, Just) else pure(()))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_there)  #166 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def linkTo(address: T.Any) -> Process[Unit]:  #172 (line in Coconut source)
    """
    linkTo :: Resolvable a => a -> Process ()
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_if_there)(link, address)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linkTo)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def killProc(address: T.Any, reason: str) -> Process[Unit]:  #179 (line in Coconut source)
    """
    killProc :: Resolvable p => p -> String -> Process ()
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_if_there)(_coconut_complex_partial(kill, {1: reason}, 2, ()), address)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killProc)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def exitProc(address: T.Any, reason: T.Any) -> Process[Unit]:  #186 (line in Coconut source)
    """
    exitProc :: (Resolvable p, Serializable m) => p -> m -> Process ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_if_there)(_coconut_complex_partial(exit, {1: reason}, 2, ()), address)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitProc)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def monitor(address: T.Any) -> Process[Maybe[MonitorRef]]:  #193 (line in Coconut source)
    """
    monitor :: Resolvable a => a -> Process (Maybe MonitorRef)
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(resolve(address).__bind__)(  #197 (line in Coconut source)
        lambda found: (  #198 (line in Coconut source)
            monitorPid(found.x).__fmap__(Just)  #199 (line in Coconut source)
            if (isinstance)(found, Just)  #200 (line in Coconut source)
            else pure(nothing)))  #201 (line in Coconut source)


# Waiting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitor)  #193 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _ended(ref: MonitorRef) -> Match[DiedReason]:  #209 (line in Coconut source)
    return _coconut_tail_call_of(matchIf)(  #209 (line in Coconut source)
        ProcessMonitorNotification, lambda gone: gone.ref == ref, lambda gone: pure(gone.reason))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def awaitExit(address: T.Any) -> Process[Unit]:  #214 (line in Coconut source)
    """
    awaitExit :: Resolvable a => a -> Process ()
    -- waits until a process has ended
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_if_there)(  #219 (line in Coconut source)
        (lambda pid: bracket(monitorPid(pid), unmonitor, lambda ref: receiveWait([_ended(ref),])).__fmap__(  #220 (line in Coconut source)
            const(())))  #221 (line in Coconut source)
        , address)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitExit)  #214 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def awaitResponse(address: T.Any, matches: _coconut.typing.Sequence[Match[T.Any]]) -> Process[T.Any]:  #226 (line in Coconut source)
    """
    awaitResponse :: Addressable a => a -> [Match (Either ExitReason b)] -> Process (Either ExitReason b)
    -- waits for one of these, or for that process to end
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(resolve(address).__bind__)(lambda found: (  #231 (line in Coconut source)
        bracket(monitorPid(found.x), unmonitor, lambda ref: receiveWait([  #232 (line in Coconut source)
            _ended(ref).__fmap__(lambda reason: Left(ExitOther(repr(reason)))), *matches]))  #233 (line in Coconut source)
        if (isinstance)(found, Just)  #235 (line in Coconut source)
        else pure(Left(ExitOther("UnresolvedAddress")))))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitResponse)  #226 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def isProcessAlive(pid: ProcessId) -> Process[bool]:  #240 (line in Coconut source)
    """
    isProcessAlive :: ProcessId -> Process Bool
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(getProcessInfo(pid).__fmap__)(lambda info: (isinstance)(info, Just))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProcessAlive)  #240 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #247 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def matchCond(tp: TypeForm[_coconut_typevar_A_0], cond: _coconut.typing.Callable[[_coconut_typevar_A_0], Maybe[Process[_coconut_typevar_B_0]]]) -> Match[_coconut_typevar_B_0]:  #247 (line in Coconut source)
    """
    matchCond :: Serializable a => (a -> Maybe (Process b)) -> Match b
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(matchIf)(  #251 (line in Coconut source)
        tp, lambda x: (isinstance)(cond(x), Just), lambda x: T.cast(Just[Process[_coconut_typevar_B_0]], cond(x)).x)  #252 (line in Coconut source)


# Starting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchCond)  #247 (line in Coconut source)


@do  #259 (line in Coconut source)
@_coconut_lazy_annotated  #260 (line in Coconut source)
async def spawnLinkLocal(proc: Process[T.Any]) -> Process[ProcessId]:  #260 (line in Coconut source)
    """
    spawnLinkLocal :: Process () -> Process ProcessId
    """  #263 (line in Coconut source)
    pid = await spawnLocal(proc)  #264 (line in Coconut source)
    await link(pid)  #265 (line in Coconut source)
    return pure(pid)  #266 (line in Coconut source)



@do  #269 (line in Coconut source)
@_coconut_lazy_annotated  #270 (line in Coconut source)
async def spawnMonitorLocal(proc: Process[T.Any]) -> Process[(_coconut.typing.Tuple[ProcessId, MonitorRef])]:  #270 (line in Coconut source)
    """
    spawnMonitorLocal :: Process () -> Process (ProcessId, MonitorRef)
    """  #273 (line in Coconut source)
    pid = await spawnLocal(proc)  #274 (line in Coconut source)
    ref = await monitorPid(pid)  #275 (line in Coconut source)
    return pure((pid, ref))  #276 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def spawnSignalled(  #279 (line in Coconut source)
    before: Process[_coconut_typevar_A_1],  #280 (line in Coconut source)
    after: _coconut.typing.Callable[[_coconut_typevar_A_1], Process[T.Any]]  #281 (line in Coconut source)
    ) -> Process[ProcessId]:  #282 (line in Coconut source)
    """
    spawnSignalled :: Process a -> (a -> Process ()) -> Process ProcessId
    -- gives its ID once the first of these is done, or fails if that does
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_started)(lambda tell: getSelfPid.__bind__(lambda us: before.__bind__(  #287 (line in Coconut source)
        lambda x: tell(us).__bind__(lambda _: after(x)))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnSignalled)  #279 (line in Coconut source)


@do  #292 (line in Coconut source)
@_coconut_lazy_annotated  #293 (line in Coconut source)
async def _started(  #293 (line in Coconut source)
    proc: _coconut.typing.Callable[[_coconut.typing.Callable[[ProcessId], Process[Unit]]], Process[T.Any]]  #294 (line in Coconut source)
    ) -> Process[ProcessId]:  #295 (line in Coconut source)
    """Start a process, and wait until it says which it is."""  #296 (line in Coconut source)
    there, here = await newChan(ProcessId)  #297 (line in Coconut source)
    _, ref = await spawnMonitorLocal(proc(_coconut_partial(sendChan, there)))  #298 (line in Coconut source)
    return (  #299 (line in Coconut source)
        (finally_)(  #303 (line in Coconut source)
        receiveWait([  #300 (line in Coconut source)
            matchChan(here, pure),  #301 (line in Coconut source)
            _ended(ref).__fmap__(lambda reason: reason).__fmap__(Left)]),  #302 (line in Coconut source)
        unmonitor(ref))  #303 (line in Coconut source)
        ).__bind__(  #304 (line in Coconut source)
        lambda found: die(ExitOther(repr(found.x))) if (isinstance)(found, Left) else pure(  #305 (line in Coconut source)
            found))  #306 (line in Coconut source)



@do  #311 (line in Coconut source)
@_coconut_lazy_annotated  #312 (line in Coconut source)
async def linkOnFailure(them: ProcessId) -> Process[Unit]:  #312 (line in Coconut source)
    """
    linkOnFailure :: ProcessId -> Process ()
    -- as link, except if they end normally
    """  #316 (line in Coconut source)
    us = await getSelfPid  #317 (line in Coconut source)
    thread = await liftIO(myThreadId)  #318 (line in Coconut source)

    @do  #320 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "Unit": lambda: not TYPE_CHECKING and Unit})  #321 (line in Coconut source)
    async def watch() -> Process[Unit]:  #321 (line in Coconut source)
        ours = await monitorPid(us)  #322 (line in Coconut source)
        theirs = await monitorPid(them)  #323 (line in Coconut source)
        reason = await receiveWait([  #324 (line in Coconut source)
            _ended(ours).__fmap__(const(DiedNormal())), _ended(theirs)])  #325 (line in Coconut source)
        return pure(()) if reason == DiedNormal() else (  #327 (line in Coconut source)
            liftIO(throwTo(thread, ProcessLinkException(them, reason))))  #328 (line in Coconut source)


    await spawnLocal(watch())  #331 (line in Coconut source)
    return pure(())  #332 (line in Coconut source)



@_coconut_tco  #335 (line in Coconut source)
def whereisOrStart(name: str, proc: Process[T.Any]) -> Process[ProcessId]:  #335 (line in Coconut source)
    """
    whereisOrStart :: String -> Process () -> Process ProcessId
    -- the process that has a name, or a new one, which gets it
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(_started)(lambda tell: _register_or_find(name, proc, tell))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whereisOrStart)  #335 (line in Coconut source)


@do  #343 (line in Coconut source)
@_coconut_lazy_annotated  #344 (line in Coconut source)
async def _register_or_find(  #344 (line in Coconut source)
    name: str,  #345 (line in Coconut source)
    proc: Process[T.Any],  #346 (line in Coconut source)
    tell: _coconut.typing.Callable[[ProcessId], Process[Unit]]  #347 (line in Coconut source)
    ) -> Process[Unit]:  #348 (line in Coconut source)
    us = await getSelfPid  #349 (line in Coconut source)
    taken = await catchIf(  #350 (line in Coconut source)
        lambda exc: (isinstance)(exc, ProcessRegistrationException),  #351 (line in Coconut source)
        register(name, us).__fmap__(const(us)),  #352 (line in Coconut source)
        lambda exc: pure(exc.owner.x))  #353 (line in Coconut source)
    await tell(taken)  #355 (line in Coconut source)
    return proc.__fmap__(const(())) if taken == us else pure(())  #356 (line in Coconut source)



@remotable  #359 (line in Coconut source)
@do  #360 (line in Coconut source)
@_coconut_lazy_annotated  #361 (line in Coconut source)
async def _register_self(name: str, target: ProcessId) -> Process[Unit]:  #361 (line in Coconut source)
    us = await getSelfPid  #362 (line in Coconut source)
    await register(name, us)  #363 (line in Coconut source)
    await send(target, _Registered(us))  #364 (line in Coconut source)
    return expect(Unit)  #365 (line in Coconut source)



class _Registered(_coconut.NamedTuple("_Registered", [("pid", 'ProcessId')])):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('pid',)  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        pid: ProcessId  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #368 (line in Coconut source)


@do  #371 (line in Coconut source)
@_coconut_lazy_annotated  #372 (line in Coconut source)
async def whereisOrStartRemote(  #372 (line in Coconut source)
    nid: NodeId,  #373 (line in Coconut source)
    name: str,  #374 (line in Coconut source)
    proc: Closure[Process[T.Any]]  #375 (line in Coconut source)
    ) -> Process[Maybe[ProcessId]]:  #376 (line in Coconut source)
    """
    whereisOrStartRemote :: NodeId -> String -> Closure (Process ()) -> Process (Maybe ProcessId)
    -- nothing if that node can't be reached
    """  #380 (line in Coconut source)
    node = await monitorNode(nid)  #381 (line in Coconut source)
    gone: Match[T.Any] = matchIf(  #382 (line in Coconut source)
        NodeMonitorNotification, lambda gone: gone.ref == node, lambda _: pure(nothing))  #383 (line in Coconut source)
    await whereisRemoteAsync(nid, name)  #385 (line in Coconut source)
    found = await receiveWait([  #386 (line in Coconut source)
        gone,  #387 (line in Coconut source)
        matchIf(  #388 (line in Coconut source)
            WhereIsReply, lambda reply: reply.label == name, lambda reply: pure(Just(reply.pid)))])  #389 (line in Coconut source)
    result = await (  #392 (line in Coconut source)
        pure(found) if found == nothing  #393 (line in Coconut source)
        else pure(found.x) if (isinstance)(found.x, Just)  #394 (line in Coconut source)
        else _start_remote(nid, name, proc, gone))  #395 (line in Coconut source)
    await unmonitor(node)  #397 (line in Coconut source)
    return pure(result)  #398 (line in Coconut source)



@do  #401 (line in Coconut source)
@_coconut_lazy_annotated  #402 (line in Coconut source)
async def _start_remote(  #402 (line in Coconut source)
    nid: NodeId,  #403 (line in Coconut source)
    name: str,  #404 (line in Coconut source)
    proc: Closure[Process[T.Any]],  #405 (line in Coconut source)
    gone: Match[T.Any]  #406 (line in Coconut source)
    ) -> Process[Maybe[ProcessId]]:  #407 (line in Coconut source)
    us = await getSelfPid  #408 (line in Coconut source)
    ref = await spawnAsync(nid, seqCP(mkClosure(_register_self)(name, us), proc))  #409 (line in Coconut source)
    pid = await receiveWait([  #410 (line in Coconut source)
        gone, matchIf(DidSpawn, lambda did: did.ref == ref, lambda did: pure(Just(did.pid)))])  #411 (line in Coconut source)
    if not (isinstance)(pid, Just):  #413 (line in Coconut source)
        return pure(nothing)  #414 (line in Coconut source)
    watching = await monitorPid(pid.x)  #415 (line in Coconut source)
    ready = await receiveWait([  #416 (line in Coconut source)
        gone,  #417 (line in Coconut source)
        matchIf(_Registered, lambda did: did.pid == pid.x, lambda _: pure(True)),  #418 (line in Coconut source)
        _ended(watching).__fmap__(const(False))])  #419 (line in Coconut source)
    await unmonitor(watching)  #421 (line in Coconut source)
    if ready == True:  #422 (line in Coconut source)
        await send(pid.x, ())  #423 (line in Coconut source)
        return pure(pid)  #424 (line in Coconut source)
    # (somebody else was faster)
    return pure(nothing) if ready == nothing else whereisOrStartRemote(nid, name, proc)  #426 (line in Coconut source)



@_coconut_tco  #429 (line in Coconut source)
def times(n: int, proc: Process[T.Any]) -> Process[Unit]:  #429 (line in Coconut source)
    """
    times :: Int -> Process () -> Process ()
    """  #432 (line in Coconut source)
    if n <= 0:  #433 (line in Coconut source)
        return _coconut_tail_call_of(Process.__pure__)(())  #433 (line in Coconut source)
    return _coconut_tail_call_of(proc.__bind__)(lambda _: times(n - 1, proc))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(times)  #429 (line in Coconut source)


__all__ = [  #436 (line in Coconut source)
    "ExitReason",  #437 (line in Coconut source)
    "ExitNormal",  #438 (line in Coconut source)
    "ExitShutdown",  #439 (line in Coconut source)
    "ExitOther",  #440 (line in Coconut source)
    "Shutdown",  #441 (line in Coconut source)
    "Recipient",  #442 (line in Coconut source)
    "Pid",  #443 (line in Coconut source)
    "Registered",  #444 (line in Coconut source)
    "RemoteRegistered",  #445 (line in Coconut source)
    "Addressable",  #446 (line in Coconut source)
    "resolve",  #447 (line in Coconut source)
    "sendTo",  #448 (line in Coconut source)
    "deliver",  #449 (line in Coconut source)
    "resolveOrDie",  #450 (line in Coconut source)
    "whereisRemote",  #451 (line in Coconut source)
    "linkTo",  #452 (line in Coconut source)
    "killProc",  #453 (line in Coconut source)
    "exitProc",  #454 (line in Coconut source)
    "monitor",  #455 (line in Coconut source)
    "awaitExit",  #456 (line in Coconut source)
    "awaitResponse",  #457 (line in Coconut source)
    "isProcessAlive",  #458 (line in Coconut source)
    "matchCond",  #459 (line in Coconut source)
    "spawnLinkLocal",  #460 (line in Coconut source)
    "spawnMonitorLocal",  #461 (line in Coconut source)
    "spawnSignalled",  #462 (line in Coconut source)
    "linkOnFailure",  #463 (line in Coconut source)
    "whereisOrStart",  #464 (line in Coconut source)
    "whereisOrStartRemote",  #465 (line in Coconut source)
    "times"]  #466 (line in Coconut source)
