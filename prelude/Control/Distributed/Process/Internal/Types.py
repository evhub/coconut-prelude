#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x60b65b2e

# Compiled with Coconut version 3.4.0-post_dev130
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Internal/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Internal.Types: nodes, processes, and what they
send each other.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import queue as _queue  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import weakref as _weakref  #8 (line in Coconut source)

from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import decode  #15 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import encode  #15 (line in Coconut source)
from prelude.Control.Distributed.Static import Closure  #16 (line in Coconut source)
from prelude.Control.Distributed.Static import RemoteTable  #16 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #18 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #19 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #19 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #20 (line in Coconut source)
from prelude.Network.Transport import Connection  #21 (line in Coconut source)
from prelude.Network.Transport import EndPoint  #21 (line in Coconut source)
from prelude.Network.Transport import EndPointAddress  #21 (line in Coconut source)


# Names:


@deriving(Ord)  #27 (line in Coconut source)
class NodeId(_coconut.NamedTuple("NodeId", [("nodeAddress", 'EndPointAddress')])):  #28 (line in Coconut source)
    """
    newtype NodeId = NodeId {nodeAddress :: EndPointAddress}
    """  #31 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('nodeAddress',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        nodeAddress: EndPointAddress  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nodeAddress,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __show__(self) -> str:  #33 (line in Coconut source)
        return "nid://" + self.nodeAddress.__show__()  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nodeAddress',))  #33 (line in Coconut source)

@deriving(Ord)  #36 (line in Coconut source)
class LocalProcessId(_coconut.NamedTuple("LocalProcessId", [("lpidUnique", 'int'), ("lpidCounter", 'int')])):  #37 (line in Coconut source)
    """
    data LocalProcessId = LocalProcessId {lpidUnique :: Int32, lpidCounter :: Int32}
    """  #40 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('lpidUnique', 'lpidCounter')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        lpidUnique: int  #37 (line in Coconut source)
        lpidCounter: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lpidUnique, lpidCounter,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lpidUnique', 'lpidCounter'))  #37 (line in Coconut source)

@deriving(Ord)  #43 (line in Coconut source)
class ProcessId(_coconut.NamedTuple("ProcessId", [("processNodeId", 'NodeId'), ("processLocalId", 'LocalProcessId')])):  #44 (line in Coconut source)
    """
    data ProcessId = ProcessId {processNodeId :: NodeId, processLocalId :: LocalProcessId}
    """  #47 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('processNodeId', 'processLocalId')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        processNodeId: NodeId  #44 (line in Coconut source)
        processLocalId: LocalProcessId  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (processNodeId, processLocalId,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __show__(self) -> str:  #49 (line in Coconut source)
        return f"pid://{self.processNodeId.nodeAddress.__show__()}:{self.processLocalId.lpidCounter}"  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('processNodeId', 'processLocalId'))  #50 (line in Coconut source)

@deriving(Ord)  #53 (line in Coconut source)
class SendPortId(_coconut.NamedTuple("SendPortId", [("sendPortProcessId", 'ProcessId'), ("sendPortLocalId", 'int')])):  #54 (line in Coconut source)
    """
    data SendPortId = SendPortId {sendPortProcessId :: ProcessId, sendPortLocalId :: Int32}
    """  #57 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('sendPortProcessId', 'sendPortLocalId')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        sendPortProcessId: ProcessId  #54 (line in Coconut source)
        sendPortLocalId: int  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sendPortProcessId, sendPortLocalId,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    def __show__(self) -> str:  #59 (line in Coconut source)
        return "c" + self.sendPortProcessId.__show__()[1:] + f":{self.sendPortLocalId}"  #60 (line in Coconut source)


    #: data Identifier = NodeIdentifier NodeId | ProcessIdentifier ProcessId | SendPortIdentifier SendPortId
    #: -- (here, just any of these)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sendPortProcessId', 'sendPortLocalId'))  #60 (line in Coconut source)

if TYPE_CHECKING:  #65 (line in Coconut source)
    Identifier = _coconut.TypeAliasType("Identifier", '_coconut.typing.Union[NodeId, ProcessId, SendPortId]')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    Identifier = _coconut_type_alias('Identifier', '_coconut.typing.Union[NodeId, ProcessId, SendPortId]', _coconut.globals())  #65 (line in Coconut source)



if TYPE_CHECKING:  #68 (line in Coconut source)
    def nodeOf(x: Identifier) -> NodeId:  #68 (line in Coconut source)
        """
    nodeOf :: Identifier -> NodeId
    """  #68 (line in Coconut source)

        if _coconut.isinstance(x, NodeId):  #73 (line in Coconut source)
            nid = x  #73 (line in Coconut source)
            return nid  #73 (line in Coconut source)
        if _coconut.isinstance(x, ProcessId):  #74 (line in Coconut source)
            pid = x  #74 (line in Coconut source)
            return pid.processNodeId  #74 (line in Coconut source)
        if _coconut.isinstance(x, SendPortId):  #75 (line in Coconut source)
            cid = x  #75 (line in Coconut source)
            return cid.sendPortProcessId.processNodeId  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Identifier', "return": 'NodeId'})  #68 (line in Coconut source)
    def nodeOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    nodeOf :: Identifier -> NodeId
    """  #68 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("nid" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nid")  #73 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, NodeId):  #73 (line in Coconut source)
                    _coconut_match_set_name_nid = _coconut_match_temp_0  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #73 (line in Coconut source)

                return nid  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pid" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pid")  #74 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, ProcessId):  #74 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_temp_1  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #74 (line in Coconut source)

                return pid.processNodeId  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cid" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cid")  #75 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, SendPortId):  #75 (line in Coconut source)
                    _coconut_match_set_name_cid = _coconut_match_temp_2  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                cid = _coconut_match_set_name_cid  #75 (line in Coconut source)

                return cid.sendPortProcessId.processNodeId  #75 (line in Coconut source)



        if _coconut_match_check_0 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nodeOf', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




@_coconut_tco  #78 (line in Coconut source)
def nullProcessId(nid: NodeId) -> ProcessId:  #78 (line in Coconut source)
    """
    nullProcessId :: NodeId -> ProcessId
    -- one that no process has
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(ProcessId)(nid, LocalProcessId(0, 0))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullProcessId)  #78 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def impliesDeathOf(dying: Identifier, other: Identifier) -> bool:  #86 (line in Coconut source)
        """
    impliesDeathOf :: Identifier -> Identifier -> Bool
    -- a node's processes end with it, and a process' ports with that
    """  #86 (line in Coconut source)

        if _coconut.isinstance(dying, NodeId):  #92 (line in Coconut source)
            nid = dying  #92 (line in Coconut source)
            return nodeOf(other) == nid  #92 (line in Coconut source)
        if _coconut.isinstance(dying, ProcessId) and _coconut.isinstance(other, SendPortId):  #93 (line in Coconut source)
            pid = dying  #94 (line in Coconut source)
            cid = other  #94 (line in Coconut source)
            return (cid.sendPortProcessId == pid)  #94 (line in Coconut source)
        return dying == other  #96 (line in Coconut source)


# Messages:


else:  #86 (line in Coconut source)
    @_coconut_match_params('0 dying, other', {"dying": 'Identifier', "other": 'Identifier', "return": 'bool'})  #86 (line in Coconut source)
    def impliesDeathOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """
    impliesDeathOf :: Identifier -> Identifier -> Bool
    -- a node's processes end with it, and a process' ports with that
    """  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("nid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("nid")  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #92 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, NodeId):  #92 (line in Coconut source)
                    _coconut_match_set_name_nid = _coconut_match_temp_3  #92 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_4  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                nid = _coconut_match_set_name_nid  #92 (line in Coconut source)
                other = _coconut_match_set_name_other  #92 (line in Coconut source)

                return nodeOf(other) == nid  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("cid" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pid")  #93 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cid")  #93 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, ProcessId):  #93 (line in Coconut source)
                    _coconut_match_set_name_pid = _coconut_match_temp_5  #93 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, SendPortId):  #93 (line in Coconut source)
                        _coconut_match_set_name_cid = _coconut_match_temp_6  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                pid = _coconut_match_set_name_pid  #93 (line in Coconut source)
                cid = _coconut_match_set_name_cid  #93 (line in Coconut source)

                return (cid.sendPortProcessId == pid)  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("dying" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("dying")  #96 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #96 (line in Coconut source)
                _coconut_match_set_name_dying = _coconut_match_temp_7  #96 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_8  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                dying = _coconut_match_set_name_dying  #96 (line in Coconut source)
                other = _coconut_match_set_name_other  #96 (line in Coconut source)

                return dying == other  #96 (line in Coconut source)






        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def impliesDeathOf', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




class _coconut_union_Message(_coconut.union_base):  #102 (line in Coconut source)
    """
    data Message = EncodedMessage {messageEncoding :: ByteString} | UnencodedMessage a
    -- anything, whose type isn't known until it's asked for
    """  #106 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EncodedMessage], _coconut.typing.Type[UnencodedMessage]], ...]]'  #102 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        _coconut_union_variants = ('EncodedMessage', 'UnencodedMessage')  #102 (line in Coconut source)

    if TYPE_CHECKING:  #111 (line in Coconut source)
        def __show__(self: Message) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
                if _coconut.isinstance(self, EncodedMessage) or _coconut.isinstance(self, UnencodedMessage):  #111 (line in Coconut source)
                    pass  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #111 (line in Coconut source)
            if _coconut.isinstance(self, EncodedMessage):  #113 (line in Coconut source)
                bs = self.messageEncoding  #113 (line in Coconut source)
                return repr(bs)  #113 (line in Coconut source)
            if _coconut.isinstance(self, UnencodedMessage):  #114 (line in Coconut source)
                x = self.messagePayload  #114 (line in Coconut source)
                return "[unencoded message] :: " + type(x).__name__  #114 (line in Coconut source)


            raise _coconut.NotImplementedError  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #111 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #111 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #111 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
            if not _coconut_match_check_2:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, EncodedMessage):  #113 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is EncodedMessage and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, EncodedMessage, 'EncodedMessage', 1)  #113 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #113 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_10[0]  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_2 = True  #113 (line in Coconut source)
                if _coconut_match_check_2:  #113 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #113 (line in Coconut source)

                    return repr(bs)  #113 (line in Coconut source)

            if not _coconut_match_check_2:  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, UnencodedMessage):  #114 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is UnencodedMessage and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, UnencodedMessage, 'UnencodedMessage', 1)  #114 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_12[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_2 = True  #114 (line in Coconut source)
                if _coconut_match_check_2:  #114 (line in Coconut source)
                    x = _coconut_match_set_name_x  #114 (line in Coconut source)

                    return "[unencoded message] :: " + type(x).__name__  #114 (line in Coconut source)



            if _coconut_match_check_2 is False:  #111 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #102 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #102 (line in Coconut source)
class EncodedMessage(_coconut_union_Message, _coconut.NamedTuple("EncodedMessage", [("messageEncoding", 'bytes')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('messageEncoding',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        messageEncoding: bytes  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messageEncoding,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messageEncoding',))  #107 (line in Coconut source)
class UnencodedMessage(_coconut_union_Message, _coconut.NamedTuple("UnencodedMessage", [("messagePayload", 'T.Any')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('messagePayload',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        messagePayload: T.Any  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (messagePayload,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('messagePayload',))  #108 (line in Coconut source)

if TYPE_CHECKING:  #102 (line in Coconut source)
    Message: _coconut.typing.TypeAlias = EncodedMessage | UnencodedMessage  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (EncodedMessage, UnencodedMessage)  #102 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #102 (line in Coconut source)
    Message = _coconut_union_Message  #102 (line in Coconut source)

def createMessage(x: T.Any) -> Message:  #117 (line in Coconut source)
    """
    createMessage :: Serializable a => a -> Message
    -- (made sure of that it can be sent, but as it is, since it's often not going anywhere)
    """  #121 (line in Coconut source)
    return UnencodedMessage(ident(x, side_effect=encode))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createMessage)  #117 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    def isEncoded(msg: Message) -> bool:  #125 (line in Coconut source)
        """
    isEncoded :: Message -> Bool
    """  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(msg, EncodedMessage) or _coconut.isinstance(msg, UnencodedMessage):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(msg)  #125 (line in Coconut source)
        if _coconut.isinstance(msg, EncodedMessage):  #130 (line in Coconut source)
            return True  #130 (line in Coconut source)
        if _coconut.isinstance(msg, UnencodedMessage):  #131 (line in Coconut source)
            return False  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('1 msg', {"msg": 'Message', "return": 'bool'})  #125 (line in Coconut source)
    def isEncoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """
    isEncoded :: Message -> Bool
    """  #125 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_3:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, EncodedMessage):  #130 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is EncodedMessage and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, EncodedMessage, 'EncodedMessage', 1)  #130 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)

                return True  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, UnencodedMessage):  #131 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is UnencodedMessage and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, UnencodedMessage, 'UnencodedMessage', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)

                return False  #131 (line in Coconut source)



        if _coconut_match_check_3 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isEncoded', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def messageToPayload(msg: Message) -> bytes:  #134 (line in Coconut source)
        """
    messageToPayload :: Message -> [ByteString]
    """  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(msg, EncodedMessage) or _coconut.isinstance(msg, UnencodedMessage):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(msg)  #134 (line in Coconut source)
        if _coconut.isinstance(msg, EncodedMessage):  #139 (line in Coconut source)
            bs = msg.messageEncoding  #139 (line in Coconut source)
            return bs  #139 (line in Coconut source)
        if _coconut.isinstance(msg, UnencodedMessage):  #140 (line in Coconut source)
            x = msg.messagePayload  #140 (line in Coconut source)
            return encode(x)  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('1 msg', {"msg": 'Message', "return": 'bytes'})  #134 (line in Coconut source)
    def messageToPayload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    messageToPayload :: Message -> [ByteString]
    """  #134 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_4:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, EncodedMessage):  #139 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is EncodedMessage and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, EncodedMessage, 'EncodedMessage', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_18[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #139 (line in Coconut source)

                return bs  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, UnencodedMessage):  #140 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is UnencodedMessage and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, UnencodedMessage, 'UnencodedMessage', 1)  #140 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                return _coconut_tail_call_of(encode)(x)  #140 (line in Coconut source)



        if _coconut_match_check_4 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def messageToPayload', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




def payloadToMessage(bs: bytes) -> Message:  #143 (line in Coconut source)
    """
    payloadToMessage :: [ByteString] -> Message
    -- what couldn't be read (as when its module hasn't been imported) can still
    --  be forwarded, or read later
    """  #148 (line in Coconut source)
    try:  #149 (line in Coconut source)
        return UnencodedMessage(decode(bs))  #150 (line in Coconut source)
    except Exception:  #151 (line in Coconut source)
        return EncodedMessage(bs)  #152 (line in Coconut source)


# Channels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(payloadToMessage)  #143 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #159 (line in Coconut source)
if TYPE_CHECKING:  #159 (line in Coconut source)
    class _coconut_data_fields_SendPort(_coconut.typing.Tuple['SendPortId'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #159 (line in Coconut source)
        __match_args__ = ('sendPortId',)  #159 (line in Coconut source)
        def __new__(cls, sendPortId: 'SendPortId') -> 'SendPort[_coconut.typing.Any]':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def sendPortId(self) -> 'SendPortId':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    class _coconut_data_fields_SendPort(_coconut.NamedTuple("SendPort", [("sendPortId", 'SendPortId')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #159 (line in Coconut source)
        __slots__ = ()  #159 (line in Coconut source)
@deriving(Ord)  #158 (line in Coconut source)
class SendPort(_coconut_data_fields_SendPort[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #159 (line in Coconut source)
    """
    newtype SendPort a = SendPort {sendPortId :: SendPortId}
    -- can be sent to others
    """  #163 (line in Coconut source)

    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('sendPortId',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        sendPortId: SendPortId  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sendPortId,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)

    @_coconut_tco  #165 (line in Coconut source)
    def __show__(self) -> str:  #165 (line in Coconut source)
        return _coconut_tail_call_of(self.sendPortId.__show__)()  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sendPortId',))  #165 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #183 (line in Coconut source)
if TYPE_CHECKING:  #168 (line in Coconut source)
    class _coconut_data_fields_ReceivePort(_coconut.typing.Tuple['STM[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #168 (line in Coconut source)
        __match_args__ = ('receiveSTM',)  #168 (line in Coconut source)
        def __new__(cls, receiveSTM: 'STM[_coconut_typevar_A_1]'):  #168 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #168 (line in Coconut source)
        @_coconut.property  #168 (line in Coconut source)
        def receiveSTM(self) -> 'STM[_coconut_typevar_A_1]':  #168 (line in Coconut source)
            raise _coconut.NotImplementedError()  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    class _coconut_data_fields_ReceivePort(_coconut.NamedTuple("ReceivePort", [("receiveSTM", 'STM[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #168 (line in Coconut source)
        __slots__ = ()  #168 (line in Coconut source)
class ReceivePort(_coconut_data_fields_ReceivePort[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #168 (line in Coconut source)
    """
    newtype ReceivePort a = ReceivePort {receiveSTM :: STM a}
    -- can't
    """  #172 (line in Coconut source)

    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('receiveSTM',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        receiveSTM: STM[_coconut_typevar_A_1]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receiveSTM,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> ReceivePort[_coconut_typevar_B_0]:  #174 (line in Coconut source)
        return ReceivePort(self.receiveSTM.__fmap__(func))  #175 (line in Coconut source)


    @staticmethod  #177 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> ReceivePort[_coconut_typevar_B_1]:  #178 (line in Coconut source)
        return ReceivePort(STM.__pure__(x))  #178 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], ReceivePort[_coconut_typevar_B_2]]) -> ReceivePort[_coconut_typevar_B_2]:  #180 (line in Coconut source)
        return ReceivePort(self.receiveSTM.__bind__(lambda x: func(x).receiveSTM))  #181 (line in Coconut source)


    def __alt__(self, other: ReceivePort[_coconut_typevar_B_3]) -> ReceivePort[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #183 (line in Coconut source)
        return ReceivePort(self.receiveSTM.__alt__(other.receiveSTM))  #184 (line in Coconut source)


    @staticmethod  #186 (line in Coconut source)
    def __empty__() -> ReceivePort[T.Any]:  #187 (line in Coconut source)
        return ReceivePort(STM.__empty__())  #187 (line in Coconut source)


    def __repr__(self) -> str:  #189 (line in Coconut source)
        return "<ReceivePort>"  #189 (line in Coconut source)


    # What happens to processes:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receiveSTM',))  #189 (line in Coconut source)

class _coconut_union_DiedReason(_coconut.union_base):  #195 (line in Coconut source)
    """
    data DiedReason = DiedNormal | DiedException String | DiedDisconnect | DiedNodeDown | DiedUnknownId
    -- how a process ended: by itself, with an exception, or there's no way to
    --  tell since its node can't be reached any more; or there never was one
    """  #200 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DiedNormal], _coconut.typing.Type[DiedException], _coconut.typing.Type[DiedDisconnect], _coconut.typing.Type[DiedNodeDown], _coconut.typing.Type[DiedUnknownId]], ...]]'  #195 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DiedReason]]'  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        _coconut_union_variants = ('DiedNormal', 'DiedException', 'DiedDisconnect', 'DiedNodeDown', 'DiedUnknownId')  #195 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DiedReason = _coconut.class_named(_coconut_py_str('DiedReason'))(_coconut_union_DiedReason)  #195 (line in Coconut source)
class DiedNormal(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedNormal", ()), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

class DiedException(_coconut_union_DiedReason, _coconut.NamedTuple("DiedException", [("reason", 'str')]), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('reason',)  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        reason: str  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #202 (line in Coconut source)
class DiedDisconnect(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedDisconnect", ()), _coconut.union_variant):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ()  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

class DiedNodeDown(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedNodeDown", ()), _coconut.union_variant):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ()  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)

class DiedUnknownId(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedUnknownId", ()), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ()  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)



if TYPE_CHECKING:  #195 (line in Coconut source)
    DiedReason: _coconut.typing.TypeAlias = DiedNormal | DiedException | DiedDisconnect | DiedNodeDown | DiedUnknownId  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    _coconut_union_DiedReason.__union_variants__ = (DiedNormal, DiedException, DiedDisconnect, DiedNodeDown, DiedUnknownId)  #195 (line in Coconut source)
    _coconut_union_DiedReason.__union__ = _coconut_union_DiedReason  #195 (line in Coconut source)
    DiedReason = _coconut_union_DiedReason  #195 (line in Coconut source)

@deriving(Ord)  #208 (line in Coconut source)
class MonitorRef(_coconut.NamedTuple("MonitorRef", [("monitorRefIdent", 'Identifier'), ("monitorRefCounter", 'int')])):  #209 (line in Coconut source)
    """
    data MonitorRef = MonitorRef {monitorRefIdent :: Identifier, monitorRefCounter :: Int32}
    """  #212 (line in Coconut source)


    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('monitorRefIdent', 'monitorRefCounter')  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        monitorRefIdent: Identifier  #209 (line in Coconut source)
        monitorRefCounter: int  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (monitorRefIdent, monitorRefCounter,) = _coconut.data_field_getters(2)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('monitorRefIdent', 'monitorRefCounter'))  #209 (line in Coconut source)

class ProcessMonitorNotification(_coconut.NamedTuple("ProcessMonitorNotification", [("ref", 'MonitorRef'), ("pid", 'ProcessId'), ("reason", 'DiedReason')])):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('ref', 'pid', 'reason')  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        ref: MonitorRef  #215 (line in Coconut source)
        pid: ProcessId  #215 (line in Coconut source)
        reason: DiedReason  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, pid, reason,) = _coconut.data_field_getters(3)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'pid', 'reason'))  #215 (line in Coconut source)
class NodeMonitorNotification(_coconut.NamedTuple("NodeMonitorNotification", [("ref", 'MonitorRef'), ("nid", 'NodeId'), ("reason", 'DiedReason')])):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('ref', 'nid', 'reason')  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        ref: MonitorRef  #216 (line in Coconut source)
        nid: NodeId  #216 (line in Coconut source)
        reason: DiedReason  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, nid, reason,) = _coconut.data_field_getters(3)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'nid', 'reason'))  #216 (line in Coconut source)
class PortMonitorNotification(_coconut.NamedTuple("PortMonitorNotification", [("ref", 'MonitorRef'), ("cid", 'SendPortId'), ("reason", 'DiedReason')])):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('ref', 'cid', 'reason')  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        ref: MonitorRef  #217 (line in Coconut source)
        cid: SendPortId  #217 (line in Coconut source)
        reason: DiedReason  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, cid, reason,) = _coconut.data_field_getters(3)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'cid', 'reason'))  #217 (line in Coconut source)

class DidUnmonitor(_coconut.NamedTuple("DidUnmonitor", [("ref", 'MonitorRef')])):  #219 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    _coconut_is_data = True  #219 (line in Coconut source)
    __match_args__ = ('ref',)  #219 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #219 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #219 (line in Coconut source)
    def __eq__(self, other):  #219 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #219 (line in Coconut source)
    def __hash__(self):  #219 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #219 (line in Coconut source)
    if not TYPE_CHECKING:  #219 (line in Coconut source)
        ref: MonitorRef  #219 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #219 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #219 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #219 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #219 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #219 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #219 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #219 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #219 (line in Coconut source)
class DidUnlink(_coconut.NamedTuple("DidUnlink", [("ident", 'Identifier')])):  #220 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('ident',)  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        ident: Identifier  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ident,) = _coconut.data_field_getters(1)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ident',))  #220 (line in Coconut source)

class SpawnRef(_coconut.NamedTuple("SpawnRef", [("number", 'int')])):  #222 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('number',)  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        number: int  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #222 (line in Coconut source)
class DidSpawn(_coconut.NamedTuple("DidSpawn", [("ref", 'SpawnRef'), ("pid", 'ProcessId')])):  #223 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('ref', 'pid')  #223 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        ref: SpawnRef  #223 (line in Coconut source)
        pid: ProcessId  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, pid,) = _coconut.data_field_getters(2)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'pid'))  #223 (line in Coconut source)
class WhereIsReply(_coconut.NamedTuple("WhereIsReply", [("label", 'str'), ("pid", 'Maybe[ProcessId]')])):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('label', 'pid')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        label: str  #224 (line in Coconut source)
        pid: Maybe[ProcessId]  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, pid,) = _coconut.data_field_getters(2)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'pid'))  #224 (line in Coconut source)
class RegisterReply(_coconut.NamedTuple("RegisterReply", [("label", 'str'), ("ok", 'bool'), ("pid", 'Maybe[ProcessId]')])):  #225 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('label', 'ok', 'pid')  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        label: str  #225 (line in Coconut source)
        ok: bool  #225 (line in Coconut source)
        pid: Maybe[ProcessId]  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, ok, pid,) = _coconut.data_field_getters(3)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'ok', 'pid'))  #225 (line in Coconut source)

class SayMessage(_coconut.NamedTuple("SayMessage", [("sayTime", 'UTCTime'), ("sayProcess", 'ProcessId'), ("sayMessage", 'str')])):  #227 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('sayTime', 'sayProcess', 'sayMessage')  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        sayTime: UTCTime  #227 (line in Coconut source)
        sayProcess: ProcessId  #227 (line in Coconut source)
        sayMessage: str  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sayTime, sayProcess, sayMessage,) = _coconut.data_field_getters(3)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sayTime', 'sayProcess', 'sayMessage'))  #227 (line in Coconut source)


class ProcessInfo(_coconut.NamedTuple("ProcessInfo", [("infoNode", 'NodeId'), ("infoRegisteredNames", '_coconut.typing.Sequence[str]'), ("infoMessageQueueLength", 'int'), ("infoMonitors", '_coconut.typing.Sequence[((_coconut.typing.Tuple[ProcessId, MonitorRef]))]'), ("infoLinks", '_coconut.typing.Sequence[ProcessId]')])):  #230 (line in Coconut source)
    """
    data ProcessInfo
    -- who monitors a process, and who is linked to it
    """  #240 (line in Coconut source)


    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('infoNode', 'infoRegisteredNames', 'infoMessageQueueLength', 'infoMonitors', 'infoLinks')  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        infoNode: NodeId  #230 (line in Coconut source)
        infoRegisteredNames: _coconut.typing.Sequence[str]  #230 (line in Coconut source)
        infoMessageQueueLength: int  #230 (line in Coconut source)
        infoMonitors: _coconut.typing.Sequence[((_coconut.typing.Tuple[ProcessId, MonitorRef]))]  #230 (line in Coconut source)
        infoLinks: _coconut.typing.Sequence[ProcessId]  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (infoNode, infoRegisteredNames, infoMessageQueueLength, infoMonitors, infoLinks,) = _coconut.data_field_getters(5)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('infoNode', 'infoRegisteredNames', 'infoMessageQueueLength', 'infoMonitors', 'infoLinks'))  #230 (line in Coconut source)

class ProcessInfoNone(_coconut.NamedTuple("ProcessInfoNone", [("reason", 'DiedReason')])):  #243 (line in Coconut source)
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ('reason',)  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        reason: DiedReason  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #243 (line in Coconut source)


class NodeStats(_coconut.NamedTuple("NodeStats", [("nodeStatsNode", 'NodeId'), ("nodeStatsRegisteredNames", 'int'), ("nodeStatsMonitors", 'int'), ("nodeStatsLinks", 'int'), ("nodeStatsProcesses", 'int')])):  #246 (line in Coconut source)
    """
    data NodeStats
    """  #255 (line in Coconut source)


    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('nodeStatsNode', 'nodeStatsRegisteredNames', 'nodeStatsMonitors', 'nodeStatsLinks', 'nodeStatsProcesses')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        nodeStatsNode: NodeId  #246 (line in Coconut source)
        nodeStatsRegisteredNames: int  #246 (line in Coconut source)
        nodeStatsMonitors: int  #246 (line in Coconut source)
        nodeStatsLinks: int  #246 (line in Coconut source)
        nodeStatsProcesses: int  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nodeStatsNode, nodeStatsRegisteredNames, nodeStatsMonitors, nodeStatsLinks, nodeStatsProcesses,) = _coconut.data_field_getters(5)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nodeStatsNode', 'nodeStatsRegisteredNames', 'nodeStatsMonitors', 'nodeStatsLinks', 'nodeStatsProcesses'))  #246 (line in Coconut source)

class ProcessLinkException(Exception):  #258 (line in Coconut source)
    """
    data ProcessLinkException = ProcessLinkException ProcessId DiedReason
    -- a process that this one is linked to has ended
    """  #262 (line in Coconut source)

    def __init__(self, pid: ProcessId, reason: DiedReason) -> None:  #264 (line in Coconut source)
        super().__init__(pid, reason)  #265 (line in Coconut source)
        self.pid = pid  # NOQA (initialization)  #266 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #267 (line in Coconut source)


    def __str__(self) -> str:  #269 (line in Coconut source)
        return f"{self.pid.__show__()} ended: {self.reason}"  #269 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #269 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #269 (line in Coconut source)

class NodeLinkException(Exception):  #272 (line in Coconut source)
    """
    data NodeLinkException = NodeLinkException NodeId DiedReason
    """  #275 (line in Coconut source)

    def __init__(self, nid: NodeId, reason: DiedReason) -> None:  #277 (line in Coconut source)
        super().__init__(nid, reason)  #278 (line in Coconut source)
        self.nid = nid  # NOQA (initialization)  #279 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #280 (line in Coconut source)


    def __str__(self) -> str:  #282 (line in Coconut source)
        return f"{self.nid.__show__()} is gone: {self.reason}"  #282 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #282 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)

class PortLinkException(Exception):  #285 (line in Coconut source)
    """
    data PortLinkException = PortLinkException SendPortId DiedReason
    """  #288 (line in Coconut source)

    def __init__(self, cid: SendPortId, reason: DiedReason) -> None:  #290 (line in Coconut source)
        super().__init__(cid, reason)  #291 (line in Coconut source)
        self.cid = cid  # NOQA (initialization)  #292 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #293 (line in Coconut source)


    def __str__(self) -> str:  #295 (line in Coconut source)
        return f"{self.cid.__show__()} is gone: {self.reason}"  #295 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #295 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #295 (line in Coconut source)

class ProcessRegistrationException(Exception):  #298 (line in Coconut source)
    """
    data ProcessRegistrationException = ProcessRegistrationException String (Maybe ProcessId)
    -- a name that's taken, or isn't, and by whom
    """  #302 (line in Coconut source)

    def __init__(self, label: str, owner: Maybe[ProcessId]) -> None:  #304 (line in Coconut source)
        super().__init__(label, owner)  #305 (line in Coconut source)
        self.label = label  # NOQA (initialization)  #306 (line in Coconut source)
        self.owner = owner  # NOQA (initialization)  #307 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (initialization)  #307 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #307 (line in Coconut source)

class ProcessExitException(Exception):  #310 (line in Coconut source)
    """
    data ProcessExitException = ProcessExitException ProcessId Message
    -- another process asked this one to exit
    """  #314 (line in Coconut source)

    def __init__(self, sender: ProcessId, message: Message) -> None:  #316 (line in Coconut source)
        super().__init__(sender, message)  #317 (line in Coconut source)
        self.sender = sender  # NOQA (initialization)  #318 (line in Coconut source)
        self.message = message  # NOQA (initialization)  #319 (line in Coconut source)


    def __str__(self) -> str:  #321 (line in Coconut source)
        return "exit-from=" + self.sender.__show__()  #321 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #321 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #321 (line in Coconut source)

class ProcessKillException(Exception):  #324 (line in Coconut source)
    """
    data ProcessKillException = ProcessKillException ProcessId String
    """  #327 (line in Coconut source)

    def __init__(self, sender: ProcessId, reason: str) -> None:  #329 (line in Coconut source)
        super().__init__(sender, reason)  #330 (line in Coconut source)
        self.sender = sender  # NOQA (initialization)  #331 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #332 (line in Coconut source)


    def __str__(self) -> str:  #334 (line in Coconut source)
        return f"killed-by={self.sender.__show__()},reason={self.reason}"  #334 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #334 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #334 (line in Coconut source)

class ProcessTerminationException(Exception):  #337 (line in Coconut source)
    """
    data ProcessTerminationException = ProcessTerminationException
    """  #340 (line in Coconut source)


class NodeClosedException(Exception):  #343 (line in Coconut source)
    """
    data NodeClosedException = NodeClosedException NodeId
    """  #346 (line in Coconut source)

    def __init__(self, nid: NodeId) -> None:  #348 (line in Coconut source)
        super().__init__(nid)  #349 (line in Coconut source)
        self.nid = nid  # NOQA (initialization)  #350 (line in Coconut source)


    # What nodes tell each other:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (initialization)  #350 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #350 (line in Coconut source)

class _coconut_union_ProcessSignal(_coconut.union_base):  #356 (line in Coconut source)
    """
    data ProcessSignal
    """  #359 (line in Coconut source)
    __slots__ = ()  #356 (line in Coconut source)
    if TYPE_CHECKING:  #356 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Link], _coconut.typing.Type[Unlink], _coconut.typing.Type[Monitor], _coconut.typing.Type[Unmonitor], _coconut.typing.Type[Died], _coconut.typing.Type[Spawn], _coconut.typing.Type[WhereIs], _coconut.typing.Type[Register], _coconut.typing.Type[NamedSend], _coconut.typing.Type[LocalSend], _coconut.typing.Type[LocalPortSend], _coconut.typing.Type[Kill], _coconut.typing.Type[Exit], _coconut.typing.Type[GetInfo], _coconut.typing.Type[GetNodeStats], _coconut.typing.Type[SigShutdown]], ...]]'  #356 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ProcessSignal]]'  #356 (line in Coconut source)
    else:  #356 (line in Coconut source)
        _coconut_union_variants = ('Link', 'Unlink', 'Monitor', 'Unmonitor', 'Died', 'Spawn', 'WhereIs', 'Register', 'NamedSend', 'LocalSend', 'LocalPortSend', 'Kill', 'Exit', 'GetInfo', 'GetNodeStats', 'SigShutdown')  #356 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ProcessSignal = _coconut.class_named(_coconut_py_str('ProcessSignal'))(_coconut_union_ProcessSignal)  #356 (line in Coconut source)
class Link(_coconut_union_ProcessSignal, _coconut.NamedTuple("Link", [("them", 'Identifier')]), _coconut.union_variant):  #360 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ('them',)  #360 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        them: Identifier  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (them,) = _coconut.data_field_getters(1)  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('them',))  #360 (line in Coconut source)
class Unlink(_coconut_union_ProcessSignal, _coconut.NamedTuple("Unlink", [("them", 'Identifier')]), _coconut.union_variant):  #361 (line in Coconut source)
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ('them',)  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        them: Identifier  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (them,) = _coconut.data_field_getters(1)  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('them',))  #361 (line in Coconut source)
class Monitor(_coconut_union_ProcessSignal, _coconut.NamedTuple("Monitor", [("ref", 'MonitorRef')]), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ('ref',)  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        ref: MonitorRef  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #362 (line in Coconut source)
class Unmonitor(_coconut_union_ProcessSignal, _coconut.NamedTuple("Unmonitor", [("ref", 'MonitorRef')]), _coconut.union_variant):  #363 (line in Coconut source)
    __slots__ = ()  #363 (line in Coconut source)
    _coconut_is_data = True  #363 (line in Coconut source)
    __match_args__ = ('ref',)  #363 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #363 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #363 (line in Coconut source)
    def __eq__(self, other):  #363 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #363 (line in Coconut source)
    def __hash__(self):  #363 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #363 (line in Coconut source)
    if not TYPE_CHECKING:  #363 (line in Coconut source)
        ref: MonitorRef  #363 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #363 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #363 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #363 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #363 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #363 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #363 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #363 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #363 (line in Coconut source)
class Died(_coconut_union_ProcessSignal, _coconut.NamedTuple("Died", [("them", 'Identifier'), ("reason", 'DiedReason')]), _coconut.union_variant):  #364 (line in Coconut source)
    __slots__ = ()  #364 (line in Coconut source)
    _coconut_is_data = True  #364 (line in Coconut source)
    __match_args__ = ('them', 'reason')  #364 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #364 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #364 (line in Coconut source)
    def __eq__(self, other):  #364 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #364 (line in Coconut source)
    def __hash__(self):  #364 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #364 (line in Coconut source)
    if not TYPE_CHECKING:  #364 (line in Coconut source)
        them: Identifier  #364 (line in Coconut source)
        reason: DiedReason  #364 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #364 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #364 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #364 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #364 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #364 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (them, reason,) = _coconut.data_field_getters(2)  #364 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #364 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('them', 'reason'))  #364 (line in Coconut source)
class Spawn(_coconut_union_ProcessSignal, _coconut.NamedTuple("Spawn", [("program", 'Closure[T.Any]'), ("ref", 'SpawnRef')]), _coconut.union_variant):  #365 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('program', 'ref')  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        program: Closure[T.Any]  #365 (line in Coconut source)
        ref: SpawnRef  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program, ref,) = _coconut.data_field_getters(2)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program', 'ref'))  #365 (line in Coconut source)
class WhereIs(_coconut_union_ProcessSignal, _coconut.NamedTuple("WhereIs", [("label", 'str')]), _coconut.union_variant):  #366 (line in Coconut source)
    __slots__ = ()  #366 (line in Coconut source)
    _coconut_is_data = True  #366 (line in Coconut source)
    __match_args__ = ('label',)  #366 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #366 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #366 (line in Coconut source)
    def __eq__(self, other):  #366 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #366 (line in Coconut source)
    def __hash__(self):  #366 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #366 (line in Coconut source)
        label: str  #366 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #366 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #366 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #366 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #366 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #366 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #366 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #366 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #366 (line in Coconut source)
class Register(_coconut_union_ProcessSignal, _coconut.NamedTuple("Register", [("label", 'str'), ("nid", 'NodeId'), ("pid", 'Maybe[ProcessId]'), ("force", 'bool')]), _coconut.union_variant):  #367 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ('label', 'nid', 'pid', 'force')  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        label: str  #367 (line in Coconut source)
        nid: NodeId  #367 (line in Coconut source)
        pid: Maybe[ProcessId]  #367 (line in Coconut source)
        force: bool  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, nid, pid, force,) = _coconut.data_field_getters(4)  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'nid', 'pid', 'force'))  #367 (line in Coconut source)
class NamedSend(_coconut_union_ProcessSignal, _coconut.NamedTuple("NamedSend", [("label", 'str'), ("message", 'Message')]), _coconut.union_variant):  #368 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('label', 'message')  #368 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        label: str  #368 (line in Coconut source)
        message: Message  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, message,) = _coconut.data_field_getters(2)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'message'))  #368 (line in Coconut source)
class LocalSend(_coconut_union_ProcessSignal, _coconut.NamedTuple("LocalSend", [("pid", 'ProcessId'), ("message", 'Message')]), _coconut.union_variant):  #369 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('pid', 'message')  #369 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        pid: ProcessId  #369 (line in Coconut source)
        message: Message  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, message,) = _coconut.data_field_getters(2)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'message'))  #369 (line in Coconut source)
class LocalPortSend(_coconut_union_ProcessSignal, _coconut.NamedTuple("LocalPortSend", [("cid", 'SendPortId'), ("message", 'Message')]), _coconut.union_variant):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    _coconut_is_data = True  #370 (line in Coconut source)
    __match_args__ = ('cid', 'message')  #370 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #370 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #370 (line in Coconut source)
    def __eq__(self, other):  #370 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #370 (line in Coconut source)
    def __hash__(self):  #370 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #370 (line in Coconut source)
    if not TYPE_CHECKING:  #370 (line in Coconut source)
        cid: SendPortId  #370 (line in Coconut source)
        message: Message  #370 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #370 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #370 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #370 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #370 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #370 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cid, message,) = _coconut.data_field_getters(2)  #370 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #370 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cid', 'message'))  #370 (line in Coconut source)
class Kill(_coconut_union_ProcessSignal, _coconut.NamedTuple("Kill", [("pid", 'ProcessId'), ("reason", 'str')]), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('pid', 'reason')  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        pid: ProcessId  #371 (line in Coconut source)
        reason: str  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, reason,) = _coconut.data_field_getters(2)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'reason'))  #371 (line in Coconut source)
class Exit(_coconut_union_ProcessSignal, _coconut.NamedTuple("Exit", [("pid", 'ProcessId'), ("message", 'Message')]), _coconut.union_variant):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('pid', 'message')  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        pid: ProcessId  #372 (line in Coconut source)
        message: Message  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, message,) = _coconut.data_field_getters(2)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'message'))  #372 (line in Coconut source)
class GetInfo(_coconut_union_ProcessSignal, _coconut.NamedTuple("GetInfo", [("pid", 'ProcessId')]), _coconut.union_variant):  #373 (line in Coconut source)
    __slots__ = ()  #373 (line in Coconut source)
    _coconut_is_data = True  #373 (line in Coconut source)
    __match_args__ = ('pid',)  #373 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #373 (line in Coconut source)
    def __eq__(self, other):  #373 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #373 (line in Coconut source)
    def __hash__(self):  #373 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #373 (line in Coconut source)
    if not TYPE_CHECKING:  #373 (line in Coconut source)
        pid: ProcessId  #373 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #373 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #373 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #373 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #373 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #373 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #373 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #373 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #373 (line in Coconut source)
class GetNodeStats(_coconut_union_ProcessSignal, _coconut.NamedTuple("GetNodeStats", [("nid", 'NodeId')]), _coconut.union_variant):  #374 (line in Coconut source)
    __slots__ = ()  #374 (line in Coconut source)
    _coconut_is_data = True  #374 (line in Coconut source)
    __match_args__ = ('nid',)  #374 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #374 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #374 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #374 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #374 (line in Coconut source)
    def __eq__(self, other):  #374 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #374 (line in Coconut source)
    def __hash__(self):  #374 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #374 (line in Coconut source)
    if not TYPE_CHECKING:  #374 (line in Coconut source)
        nid: NodeId  #374 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #374 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #374 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #374 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #374 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #374 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nid,) = _coconut.data_field_getters(1)  #374 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #374 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nid',))  #374 (line in Coconut source)
class SigShutdown(_coconut_union_ProcessSignal, _coconut.collections.namedtuple("SigShutdown", ()), _coconut.union_variant):  #375 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    _coconut_is_data = True  #375 (line in Coconut source)
    __match_args__ = ()  #375 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #375 (line in Coconut source)
    def __eq__(self, other):  #375 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #375 (line in Coconut source)
    def __hash__(self):  #375 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #375 (line in Coconut source)
    if not TYPE_CHECKING:  #375 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #375 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #375 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #375 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #375 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #375 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #375 (line in Coconut source)



if TYPE_CHECKING:  #356 (line in Coconut source)
    ProcessSignal: _coconut.typing.TypeAlias = Link | Unlink | Monitor | Unmonitor | Died | Spawn | WhereIs | Register | NamedSend | LocalSend | LocalPortSend | Kill | Exit | GetInfo | GetNodeStats | SigShutdown  #356 (line in Coconut source)
else:  #356 (line in Coconut source)
    _coconut_union_ProcessSignal.__union_variants__ = (Link, Unlink, Monitor, Unmonitor, Died, Spawn, WhereIs, Register, NamedSend, LocalSend, LocalPortSend, Kill, Exit, GetInfo, GetNodeStats, SigShutdown)  #356 (line in Coconut source)
    _coconut_union_ProcessSignal.__union__ = _coconut_union_ProcessSignal  #356 (line in Coconut source)
    ProcessSignal = _coconut_union_ProcessSignal  #356 (line in Coconut source)

class NCMsg(_coconut.NamedTuple("NCMsg", [("ctrlMsgSender", 'Identifier'), ("ctrlMsgSignal", 'ProcessSignal')])):  #378 (line in Coconut source)
    """
    data NCMsg = NCMsg {ctrlMsgSender :: Identifier, ctrlMsgSignal :: ProcessSignal}
    """  #381 (line in Coconut source)


    # Nodes and processes:


    # (the processes, how many there have been, the number that tells its processes
    #  from those of a node that had the same address before, and the connections
    #  from something here to something elsewhere, with whether it's opened again if
    #  it's lost)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('ctrlMsgSender', 'ctrlMsgSignal')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        ctrlMsgSender: Identifier  #378 (line in Coconut source)
        ctrlMsgSignal: ProcessSignal  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ctrlMsgSender, ctrlMsgSignal,) = _coconut.data_field_getters(2)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ctrlMsgSender', 'ctrlMsgSignal'))  #378 (line in Coconut source)

class NodeState(_coconut.NamedTuple("NodeState", [("localProcesses", 'T.Mapping[LocalProcessId, LocalProcess]'), ("localPidCounter", 'int'), ("localPidUnique", 'int'), ("localConnections", 'T.Mapping[(_coconut.typing.Tuple[Identifier, Identifier]), (_coconut.typing.Tuple[Connection, bool])]')])):  #391 (line in Coconut source)
    __slots__ = ()  #391 (line in Coconut source)
    _coconut_is_data = True  #391 (line in Coconut source)
    __match_args__ = ('localProcesses', 'localPidCounter', 'localPidUnique', 'localConnections')  #391 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #391 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #391 (line in Coconut source)
    def __eq__(self, other):  #391 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #391 (line in Coconut source)
    def __hash__(self):  #391 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #391 (line in Coconut source)
    if not TYPE_CHECKING:  #391 (line in Coconut source)
        localProcesses: T.Mapping[LocalProcessId, LocalProcess]  #391 (line in Coconut source)
        localPidCounter: int  #391 (line in Coconut source)
        localPidUnique: int  #391 (line in Coconut source)
        localConnections: T.Mapping[(_coconut.typing.Tuple[Identifier, Identifier]), (_coconut.typing.Tuple[Connection, bool])]  #391 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #391 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #391 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #391 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #391 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #391 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localProcesses, localPidCounter, localPidUnique, localConnections,) = _coconut.data_field_getters(4)  #391 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #391 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localProcesses', 'localPidCounter', 'localPidUnique', 'localConnections'))  #391 (line in Coconut source)


class LocalNode(_coconut.NamedTuple("LocalNode", [("localNodeId", 'NodeId'), ("localEndPoint", 'EndPoint'), ("localState", 'TVar[_coconut.typing.Optional[NodeState]]'), ("localCtrlChan", '_queue.SimpleQueue[NCMsg]'), ("remoteTable", 'RemoteTable')])):  #399 (line in Coconut source)
    """
    data LocalNode
    """  #408 (line in Coconut source)

    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ('localNodeId', 'localEndPoint', 'localState', 'localCtrlChan', 'remoteTable')  #399 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        localNodeId: NodeId  #399 (line in Coconut source)
        localEndPoint: EndPoint  #399 (line in Coconut source)
        localState: TVar[_coconut.typing.Optional[NodeState]]  #399 (line in Coconut source)
        localCtrlChan: _queue.SimpleQueue[NCMsg]  #399 (line in Coconut source)
        remoteTable: RemoteTable  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #399 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localNodeId, localEndPoint, localState, localCtrlChan, remoteTable,) = _coconut.data_field_getters(5)  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)

    def __repr__(self) -> str:  #410 (line in Coconut source)
        return f"<LocalNode {self.localNodeId.__show__()}>"  #410 (line in Coconut source)


    # (its messages, those that it didn't want yet, a number for whatever needs one,
    #  and the back ends of its channels' queues, as long as it can read them)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localNodeId', 'localEndPoint', 'localState', 'localCtrlChan', 'remoteTable'))  #410 (line in Coconut source)

class LocalProcess(_coconut.NamedTuple("LocalProcess", [("processQueue", 'TQueue[Message]'), ("processOld", 'T.List[Message]'), ("processId", 'ProcessId'), ("processCounter", 'TVar[int]'), ("processChannels", '_weakref.WeakValueDictionary[int, TVar[T.Any]]'), ("processThread", 'ThreadId'), ("processNode", 'LocalNode')])):  #415 (line in Coconut source)
    """
    data LocalProcess
    """  #426 (line in Coconut source)

    __slots__ = ()  #415 (line in Coconut source)
    _coconut_is_data = True  #415 (line in Coconut source)
    __match_args__ = ('processQueue', 'processOld', 'processId', 'processCounter', 'processChannels', 'processThread', 'processNode')  #415 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #415 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #415 (line in Coconut source)
    if not TYPE_CHECKING:  #415 (line in Coconut source)
        processQueue: TQueue[Message]  #415 (line in Coconut source)
        processOld: T.List[Message]  #415 (line in Coconut source)
        processId: ProcessId  #415 (line in Coconut source)
        processCounter: TVar[int]  #415 (line in Coconut source)
        processChannels: _weakref.WeakValueDictionary[int, TVar[T.Any]]  #415 (line in Coconut source)
        processThread: ThreadId  #415 (line in Coconut source)
        processNode: LocalNode  #415 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #415 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #415 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #415 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #415 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (processQueue, processOld, processId, processCounter, processChannels, processThread, processNode,) = _coconut.data_field_getters(7)  #415 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #415 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #428 (line in Coconut source)
        return self is other  #428 (line in Coconut source)

    def __hash__(self) -> int:  #429 (line in Coconut source)
        return id(self)  #429 (line in Coconut source)

    def __repr__(self) -> str:  #430 (line in Coconut source)
        return f"<LocalProcess {self.processId.__show__()}>"  #430 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('processQueue', 'processOld', 'processId', 'processCounter', 'processChannels', 'processThread', 'processNode'))  #430 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #433 (line in Coconut source)
if TYPE_CHECKING:  #433 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.typing.Tuple['ReaderT[LocalProcess, IO, _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #433 (line in Coconut source)
        __match_args__ = ('unProcess',)  #433 (line in Coconut source)
        def __new__(cls, unProcess: 'ReaderT[LocalProcess, IO, _coconut_typevar_A_2]'):  #433 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #433 (line in Coconut source)
        @_coconut.property  #433 (line in Coconut source)
        def unProcess(self) -> 'ReaderT[LocalProcess, IO, _coconut_typevar_A_2]':  #433 (line in Coconut source)
            raise _coconut.NotImplementedError()  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.NamedTuple("Process", [("unProcess", 'ReaderT[LocalProcess, IO, _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #433 (line in Coconut source)
        __slots__ = ()  #433 (line in Coconut source)
class Process(_coconut_data_fields_Process[_coconut_typevar_A_2], MonadNewtype[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #433 (line in Coconut source)
    """
    newtype Process a
    -- a program that has a mailbox, and an address that anybody can send to. In
    --  a do block, liftIO(io) runs an IO action
    """  #438 (line in Coconut source)

    __slots__ = ()  #433 (line in Coconut source)
    _coconut_is_data = True  #433 (line in Coconut source)
    __match_args__ = ('unProcess',)  #433 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #433 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #433 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #433 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #433 (line in Coconut source)
    def __eq__(self, other):  #433 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #433 (line in Coconut source)
    def __hash__(self):  #433 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #433 (line in Coconut source)
    if not TYPE_CHECKING:  #433 (line in Coconut source)
        unProcess: ReaderT[LocalProcess, IO, _coconut_typevar_A_2]  #433 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #433 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #433 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #433 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #433 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unProcess,) = _coconut.data_field_getters(1)  #433 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #433 (line in Coconut source)

    def __repr__(self) -> str:  #440 (line in Coconut source)
        return "<Process>"  #440 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unProcess',))  #440 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #443 (line in Coconut source)

def withProcess(func: _coconut.typing.Callable[[LocalProcess], IO[_coconut_typevar_A_3]]) -> Process[_coconut_typevar_A_3]:  #443 (line in Coconut source)
    """An action that uses the process that it's in."""  #444 (line in Coconut source)
    return Process(ReaderT(func))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcess)  #443 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #448 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def runLocalProcess(lproc: LocalProcess, proc: Process[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #448 (line in Coconut source)
    """
    runLocalProcess :: LocalProcess -> Process a -> IO a
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(Process.resolve(proc).unProcess, lproc)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLocalProcess)  #448 (line in Coconut source)


__all__ = [  #455 (line in Coconut source)
    "NodeId",  #456 (line in Coconut source)
    "LocalProcessId",  #457 (line in Coconut source)
    "ProcessId",  #458 (line in Coconut source)
    "SendPortId",  #459 (line in Coconut source)
    "Identifier",  #460 (line in Coconut source)
    "nodeOf",  #461 (line in Coconut source)
    "nullProcessId",  #462 (line in Coconut source)
    "impliesDeathOf",  #463 (line in Coconut source)
    "Message",  #464 (line in Coconut source)
    "EncodedMessage",  #465 (line in Coconut source)
    "UnencodedMessage",  #466 (line in Coconut source)
    "createMessage",  #467 (line in Coconut source)
    "isEncoded",  #468 (line in Coconut source)
    "messageToPayload",  #469 (line in Coconut source)
    "payloadToMessage",  #470 (line in Coconut source)
    "SendPort",  #471 (line in Coconut source)
    "ReceivePort",  #472 (line in Coconut source)
    "DiedReason",  #473 (line in Coconut source)
    "DiedNormal",  #474 (line in Coconut source)
    "DiedException",  #475 (line in Coconut source)
    "DiedDisconnect",  #476 (line in Coconut source)
    "DiedNodeDown",  #477 (line in Coconut source)
    "DiedUnknownId",  #478 (line in Coconut source)
    "MonitorRef",  #479 (line in Coconut source)
    "ProcessMonitorNotification",  #480 (line in Coconut source)
    "NodeMonitorNotification",  #481 (line in Coconut source)
    "PortMonitorNotification",  #482 (line in Coconut source)
    "DidUnmonitor",  #483 (line in Coconut source)
    "DidUnlink",  #484 (line in Coconut source)
    "SpawnRef",  #485 (line in Coconut source)
    "DidSpawn",  #486 (line in Coconut source)
    "WhereIsReply",  #487 (line in Coconut source)
    "RegisterReply",  #488 (line in Coconut source)
    "SayMessage",  #489 (line in Coconut source)
    "ProcessInfo",  #490 (line in Coconut source)
    "ProcessInfoNone",  #491 (line in Coconut source)
    "NodeStats",  #492 (line in Coconut source)
    "ProcessLinkException",  #493 (line in Coconut source)
    "NodeLinkException",  #494 (line in Coconut source)
    "PortLinkException",  #495 (line in Coconut source)
    "ProcessRegistrationException",  #496 (line in Coconut source)
    "ProcessExitException",  #497 (line in Coconut source)
    "ProcessKillException",  #498 (line in Coconut source)
    "ProcessTerminationException",  #499 (line in Coconut source)
    "NodeClosedException",  #500 (line in Coconut source)
    "ProcessSignal",  #501 (line in Coconut source)
    "Link",  #502 (line in Coconut source)
    "Unlink",  #503 (line in Coconut source)
    "Monitor",  #504 (line in Coconut source)
    "Unmonitor",  #505 (line in Coconut source)
    "Died",  #506 (line in Coconut source)
    "Spawn",  #507 (line in Coconut source)
    "WhereIs",  #508 (line in Coconut source)
    "Register",  #509 (line in Coconut source)
    "NamedSend",  #510 (line in Coconut source)
    "LocalSend",  #511 (line in Coconut source)
    "LocalPortSend",  #512 (line in Coconut source)
    "Kill",  #513 (line in Coconut source)
    "Exit",  #514 (line in Coconut source)
    "GetInfo",  #515 (line in Coconut source)
    "GetNodeStats",  #516 (line in Coconut source)
    "SigShutdown",  #517 (line in Coconut source)
    "NCMsg",  #518 (line in Coconut source)
    "NodeState",  #519 (line in Coconut source)
    "LocalNode",  #520 (line in Coconut source)
    "LocalProcess",  #521 (line in Coconut source)
    "Process",  #522 (line in Coconut source)
    "withProcess",  #523 (line in Coconut source)
    "runLocalProcess"]  #524 (line in Coconut source)
