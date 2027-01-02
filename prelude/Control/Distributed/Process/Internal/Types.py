#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e0cd3f8

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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




    if TYPE_CHECKING:  #116 (line in Coconut source)
        @_coconut_tco  #116 (line in Coconut source)
        def shown(self: Message) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)

            if _coconut.isinstance(self, UnencodedMessage) and _coconut.isinstance(self.messagePayload, str) and _coconut.bool():  #118 (line in Coconut source)
                _coconut_case_x_0 = self.messagePayload  #118 (line in Coconut source)
                return _coconut_case_x_0  #118 (line in Coconut source)
            if _coconut.isinstance(self, UnencodedMessage):  #119 (line in Coconut source)
                _coconut_case_x_1 = _coconut_sentinel  #119 (line in Coconut source)
                return repr(_coconut_case_x_1)  #119 (line in Coconut source)
            if _coconut.isinstance(self, EncodedMessage):  #120 (line in Coconut source)
                bs = self.messageEncoding  #120 (line in Coconut source)
                # (its types may not be known here)
                found = safe_call(decode, bs)  #122 (line in Coconut source)
                return bs.hex() if found.error is not None else str(found.result)  #123 (line in Coconut source)


            raise _coconut.NotImplementedError  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        @_coconut_tco  #116 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #116 (line in Coconut source)
        def shown(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #116 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #116 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #116 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
            if not _coconut_match_check_3:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, UnencodedMessage):  #118 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is UnencodedMessage and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, UnencodedMessage, 'UnencodedMessage', 1)  #118 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and ((_coconut.isinstance)(_coconut_match_temp_14[0], str)):  #118 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_3 = True  #118 (line in Coconut source)
                if _coconut_match_check_3:  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)

                    return x  #118 (line in Coconut source)

            if not _coconut_match_check_3:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, UnencodedMessage):  #119 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is UnencodedMessage and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, UnencodedMessage, 'UnencodedMessage', 1)  #119 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_3 = True  #119 (line in Coconut source)
                if _coconut_match_check_3:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    return repr(x)  #119 (line in Coconut source)

            if not _coconut_match_check_3:  #120 (line in Coconut source)
                if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #120 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, EncodedMessage):  #120 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is EncodedMessage and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, EncodedMessage, 'EncodedMessage', 1)  #120 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #120 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_18[0]  #120 (line in Coconut source)
                            if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                _coconut_match_check_3 = True  #120 (line in Coconut source)
                if _coconut_match_check_3:  #120 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #120 (line in Coconut source)

                    found = safe_call(decode, bs)  #122 (line in Coconut source)
                    if found.error is not None:  #123 (line in Coconut source)
                        return _coconut_tail_call_of(bs.hex)()  #123 (line in Coconut source)
                    return str(found.result)  #123 (line in Coconut source)



            if _coconut_match_check_3 is False:  #116 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def shown', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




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

def createMessage(x: T.Any) -> Message:  #126 (line in Coconut source)
    """
    createMessage :: Serializable a => a -> Message
    -- (made sure of that it can be sent, but as it is, since it's often not going anywhere)
    """  #130 (line in Coconut source)
    return UnencodedMessage(ident(x, side_effect=encode))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createMessage)  #126 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    def isEncoded(msg: Message) -> bool:  #134 (line in Coconut source)
        """
    isEncoded :: Message -> Bool
    """  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(msg, EncodedMessage) or _coconut.isinstance(msg, UnencodedMessage):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(msg)  #134 (line in Coconut source)
        if _coconut.isinstance(msg, EncodedMessage):  #139 (line in Coconut source)
            return True  #139 (line in Coconut source)
        if _coconut.isinstance(msg, UnencodedMessage):  #140 (line in Coconut source)
            return False  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_match_params('1 msg', {"msg": 'Message', "return": 'bool'})  #134 (line in Coconut source)
    def isEncoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    isEncoded :: Message -> Bool
    """  #134 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_4:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, EncodedMessage):  #139 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is EncodedMessage and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, EncodedMessage, 'EncodedMessage', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)

                return True  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, UnencodedMessage):  #140 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is UnencodedMessage and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, UnencodedMessage, 'UnencodedMessage', 1)  #140 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)

                return False  #140 (line in Coconut source)



        if _coconut_match_check_4 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isEncoded', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def messageToPayload(msg: Message) -> bytes:  #143 (line in Coconut source)
        """
    messageToPayload :: Message -> [ByteString]
    """  #143 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #143 (line in Coconut source)
            if _coconut.isinstance(msg, EncodedMessage) or _coconut.isinstance(msg, UnencodedMessage):  #143 (line in Coconut source)
                pass  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                _coconut.match_must_be_total(msg)  #143 (line in Coconut source)
        if _coconut.isinstance(msg, EncodedMessage):  #148 (line in Coconut source)
            bs = msg.messageEncoding  #148 (line in Coconut source)
            return bs  #148 (line in Coconut source)
        if _coconut.isinstance(msg, UnencodedMessage):  #149 (line in Coconut source)
            x = msg.messagePayload  #149 (line in Coconut source)
            return encode(x)  #149 (line in Coconut source)


        raise _coconut.NotImplementedError  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 msg', {"msg": 'Message', "return": 'bytes'})  #143 (line in Coconut source)
    def messageToPayload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """
    messageToPayload :: Message -> [ByteString]
    """  #143 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_5:  #148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, EncodedMessage):  #148 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is EncodedMessage and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, EncodedMessage, 'EncodedMessage', 1)  #148 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_24[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_5 = True  #148 (line in Coconut source)
            if _coconut_match_check_5:  #148 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #148 (line in Coconut source)

                return bs  #148 (line in Coconut source)

        if not _coconut_match_check_5:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, UnencodedMessage):  #149 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is UnencodedMessage and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, UnencodedMessage, 'UnencodedMessage', 1)  #149 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26[0]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_5 = True  #149 (line in Coconut source)
            if _coconut_match_check_5:  #149 (line in Coconut source)
                x = _coconut_match_set_name_x  #149 (line in Coconut source)

                return _coconut_tail_call_of(encode)(x)  #149 (line in Coconut source)



        if _coconut_match_check_5 is False:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def messageToPayload', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)




def payloadToMessage(bs: bytes) -> Message:  #152 (line in Coconut source)
    """
    payloadToMessage :: [ByteString] -> Message
    -- what couldn't be read (as when its module hasn't been imported) can still
    --  be forwarded, or read later
    """  #157 (line in Coconut source)
    try:  #158 (line in Coconut source)
        return UnencodedMessage(decode(bs))  #159 (line in Coconut source)
    except Exception:  #160 (line in Coconut source)
        return EncodedMessage(bs)  #161 (line in Coconut source)


# Channels:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(payloadToMessage)  #152 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #168 (line in Coconut source)
if TYPE_CHECKING:  #168 (line in Coconut source)
    class _coconut_data_fields_SendPort(_coconut.typing.Tuple['SendPortId'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #168 (line in Coconut source)
        __match_args__ = ('sendPortId',)  #168 (line in Coconut source)
        def __new__(cls, sendPortId: 'SendPortId') -> 'SendPort[_coconut.typing.Any]':  #168 (line in Coconut source)
            raise _coconut.NotImplementedError()  #168 (line in Coconut source)
        @_coconut.property  #168 (line in Coconut source)
        def sendPortId(self) -> 'SendPortId':  #168 (line in Coconut source)
            raise _coconut.NotImplementedError()  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    class _coconut_data_fields_SendPort(_coconut.NamedTuple("SendPort", [("sendPortId", 'SendPortId')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #168 (line in Coconut source)
        __slots__ = ()  #168 (line in Coconut source)
@deriving(Ord)  #167 (line in Coconut source)
class SendPort(_coconut_data_fields_SendPort[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #168 (line in Coconut source)
    """
    newtype SendPort a = SendPort {sendPortId :: SendPortId}
    -- can be sent to others
    """  #172 (line in Coconut source)

    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('sendPortId',)  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        sendPortId: SendPortId  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sendPortId,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)

    @_coconut_tco  #174 (line in Coconut source)
    def __show__(self) -> str:  #174 (line in Coconut source)
        return _coconut_tail_call_of(self.sendPortId.__show__)()  #174 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sendPortId',))  #174 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #177 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #187 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #192 (line in Coconut source)
if TYPE_CHECKING:  #177 (line in Coconut source)
    class _coconut_data_fields_ReceivePort(_coconut.typing.Tuple['STM[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #177 (line in Coconut source)
        __match_args__ = ('receiveSTM',)  #177 (line in Coconut source)
        def __new__(cls, receiveSTM: 'STM[_coconut_typevar_A_1]'):  #177 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def receiveSTM(self) -> 'STM[_coconut_typevar_A_1]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    class _coconut_data_fields_ReceivePort(_coconut.NamedTuple("ReceivePort", [("receiveSTM", 'STM[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #177 (line in Coconut source)
        __slots__ = ()  #177 (line in Coconut source)
class ReceivePort(_coconut_data_fields_ReceivePort[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #177 (line in Coconut source)
    """
    newtype ReceivePort a = ReceivePort {receiveSTM :: STM a}
    -- can't
    """  #181 (line in Coconut source)

    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('receiveSTM',)  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        receiveSTM: STM[_coconut_typevar_A_1]  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receiveSTM,) = _coconut.data_field_getters(1)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> ReceivePort[_coconut_typevar_B_0]:  #183 (line in Coconut source)
        return ReceivePort(self.receiveSTM.__fmap__(func))  #184 (line in Coconut source)


    @staticmethod  #186 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> ReceivePort[_coconut_typevar_B_1]:  #187 (line in Coconut source)
        return ReceivePort(STM.__pure__(x))  #187 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], ReceivePort[_coconut_typevar_B_2]]) -> ReceivePort[_coconut_typevar_B_2]:  #189 (line in Coconut source)
        return ReceivePort(self.receiveSTM.__bind__(lambda x: func(x).receiveSTM))  #190 (line in Coconut source)


    def __alt__(self, other: ReceivePort[_coconut_typevar_B_3]) -> ReceivePort[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #192 (line in Coconut source)
        return ReceivePort(self.receiveSTM.__alt__(other.receiveSTM))  #193 (line in Coconut source)


    @staticmethod  #195 (line in Coconut source)
    def __empty__() -> ReceivePort[T.Any]:  #196 (line in Coconut source)
        return ReceivePort(STM.__empty__())  #196 (line in Coconut source)


    def __repr__(self) -> str:  #198 (line in Coconut source)
        return "<ReceivePort>"  #198 (line in Coconut source)


    # What happens to processes:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receiveSTM',))  #198 (line in Coconut source)

class _coconut_union_DiedReason(_coconut.union_base):  #204 (line in Coconut source)
    """
    data DiedReason = DiedNormal | DiedException String | DiedDisconnect | DiedNodeDown | DiedUnknownId
    -- how a process ended: by itself, with an exception, or there's no way to
    --  tell since its node can't be reached any more; or there never was one
    """  #209 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DiedNormal], _coconut.typing.Type[DiedException], _coconut.typing.Type[DiedDisconnect], _coconut.typing.Type[DiedNodeDown], _coconut.typing.Type[DiedUnknownId]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DiedReason]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('DiedNormal', 'DiedException', 'DiedDisconnect', 'DiedNodeDown', 'DiedUnknownId')  #204 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DiedReason = _coconut.class_named(_coconut_py_str('DiedReason'))(_coconut_union_DiedReason)  #204 (line in Coconut source)
class DiedNormal(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedNormal", ()), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ()  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

class DiedException(_coconut_union_DiedReason, _coconut.NamedTuple("DiedException", [("reason", 'str')]), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('reason',)  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        reason: str  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #211 (line in Coconut source)
class DiedDisconnect(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedDisconnect", ()), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ()  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)

class DiedNodeDown(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedNodeDown", ()), _coconut.union_variant):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ()  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)

class DiedUnknownId(_coconut_union_DiedReason, _coconut.collections.namedtuple("DiedUnknownId", ()), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ()  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)



if TYPE_CHECKING:  #204 (line in Coconut source)
    DiedReason: _coconut.typing.TypeAlias = DiedNormal | DiedException | DiedDisconnect | DiedNodeDown | DiedUnknownId  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_DiedReason.__union_variants__ = (DiedNormal, DiedException, DiedDisconnect, DiedNodeDown, DiedUnknownId)  #204 (line in Coconut source)
    _coconut_union_DiedReason.__union__ = _coconut_union_DiedReason  #204 (line in Coconut source)
    DiedReason = _coconut_union_DiedReason  #204 (line in Coconut source)

@deriving(Ord)  #217 (line in Coconut source)
class MonitorRef(_coconut.NamedTuple("MonitorRef", [("monitorRefIdent", 'Identifier'), ("monitorRefCounter", 'int')])):  #218 (line in Coconut source)
    """
    data MonitorRef = MonitorRef {monitorRefIdent :: Identifier, monitorRefCounter :: Int32}
    """  #221 (line in Coconut source)


    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('monitorRefIdent', 'monitorRefCounter')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        monitorRefIdent: Identifier  #218 (line in Coconut source)
        monitorRefCounter: int  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (monitorRefIdent, monitorRefCounter,) = _coconut.data_field_getters(2)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('monitorRefIdent', 'monitorRefCounter'))  #218 (line in Coconut source)

class ProcessMonitorNotification(_coconut.NamedTuple("ProcessMonitorNotification", [("ref", 'MonitorRef'), ("pid", 'ProcessId'), ("reason", 'DiedReason')])):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('ref', 'pid', 'reason')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        ref: MonitorRef  #224 (line in Coconut source)
        pid: ProcessId  #224 (line in Coconut source)
        reason: DiedReason  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, pid, reason,) = _coconut.data_field_getters(3)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'pid', 'reason'))  #224 (line in Coconut source)
class NodeMonitorNotification(_coconut.NamedTuple("NodeMonitorNotification", [("ref", 'MonitorRef'), ("nid", 'NodeId'), ("reason", 'DiedReason')])):  #225 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('ref', 'nid', 'reason')  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        ref: MonitorRef  #225 (line in Coconut source)
        nid: NodeId  #225 (line in Coconut source)
        reason: DiedReason  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, nid, reason,) = _coconut.data_field_getters(3)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'nid', 'reason'))  #225 (line in Coconut source)
class PortMonitorNotification(_coconut.NamedTuple("PortMonitorNotification", [("ref", 'MonitorRef'), ("cid", 'SendPortId'), ("reason", 'DiedReason')])):  #226 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ('ref', 'cid', 'reason')  #226 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        ref: MonitorRef  #226 (line in Coconut source)
        cid: SendPortId  #226 (line in Coconut source)
        reason: DiedReason  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, cid, reason,) = _coconut.data_field_getters(3)  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'cid', 'reason'))  #226 (line in Coconut source)

class DidUnmonitor(_coconut.NamedTuple("DidUnmonitor", [("ref", 'MonitorRef')])):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('ref',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        ref: MonitorRef  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #228 (line in Coconut source)
class DidUnlink(_coconut.NamedTuple("DidUnlink", [("ident", 'Identifier')])):  #229 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('ident',)  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        ident: Identifier  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ident,) = _coconut.data_field_getters(1)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ident',))  #229 (line in Coconut source)

class SpawnRef(_coconut.NamedTuple("SpawnRef", [("number", 'int')])):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('number',)  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        number: int  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #231 (line in Coconut source)
class DidSpawn(_coconut.NamedTuple("DidSpawn", [("ref", 'SpawnRef'), ("pid", 'ProcessId')])):  #232 (line in Coconut source)
    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('ref', 'pid')  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        ref: SpawnRef  #232 (line in Coconut source)
        pid: ProcessId  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, pid,) = _coconut.data_field_getters(2)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'pid'))  #232 (line in Coconut source)
class WhereIsReply(_coconut.NamedTuple("WhereIsReply", [("label", 'str'), ("pid", 'Maybe[ProcessId]')])):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('label', 'pid')  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        label: str  #233 (line in Coconut source)
        pid: Maybe[ProcessId]  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, pid,) = _coconut.data_field_getters(2)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'pid'))  #233 (line in Coconut source)
class RegisterReply(_coconut.NamedTuple("RegisterReply", [("label", 'str'), ("ok", 'bool'), ("pid", 'Maybe[ProcessId]')])):  #234 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('label', 'ok', 'pid')  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        label: str  #234 (line in Coconut source)
        ok: bool  #234 (line in Coconut source)
        pid: Maybe[ProcessId]  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, ok, pid,) = _coconut.data_field_getters(3)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'ok', 'pid'))  #234 (line in Coconut source)

class SayMessage(_coconut.NamedTuple("SayMessage", [("sayTime", 'UTCTime'), ("sayProcess", 'ProcessId'), ("sayMessage", 'str')])):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('sayTime', 'sayProcess', 'sayMessage')  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        sayTime: UTCTime  #236 (line in Coconut source)
        sayProcess: ProcessId  #236 (line in Coconut source)
        sayMessage: str  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sayTime, sayProcess, sayMessage,) = _coconut.data_field_getters(3)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sayTime', 'sayProcess', 'sayMessage'))  #236 (line in Coconut source)


class ProcessInfo(_coconut.NamedTuple("ProcessInfo", [("infoNode", 'NodeId'), ("infoRegisteredNames", '_coconut.typing.Sequence[str]'), ("infoMessageQueueLength", 'int'), ("infoMonitors", '_coconut.typing.Sequence[((_coconut.typing.Tuple[ProcessId, MonitorRef]))]'), ("infoLinks", '_coconut.typing.Sequence[ProcessId]')])):  #239 (line in Coconut source)
    """
    data ProcessInfo
    -- who monitors a process, and who is linked to it
    """  #249 (line in Coconut source)


    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ('infoNode', 'infoRegisteredNames', 'infoMessageQueueLength', 'infoMonitors', 'infoLinks')  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        infoNode: NodeId  #239 (line in Coconut source)
        infoRegisteredNames: _coconut.typing.Sequence[str]  #239 (line in Coconut source)
        infoMessageQueueLength: int  #239 (line in Coconut source)
        infoMonitors: _coconut.typing.Sequence[((_coconut.typing.Tuple[ProcessId, MonitorRef]))]  #239 (line in Coconut source)
        infoLinks: _coconut.typing.Sequence[ProcessId]  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (infoNode, infoRegisteredNames, infoMessageQueueLength, infoMonitors, infoLinks,) = _coconut.data_field_getters(5)  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('infoNode', 'infoRegisteredNames', 'infoMessageQueueLength', 'infoMonitors', 'infoLinks'))  #239 (line in Coconut source)

class ProcessInfoNone(_coconut.NamedTuple("ProcessInfoNone", [("reason", 'DiedReason')])):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('reason',)  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        reason: DiedReason  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #252 (line in Coconut source)


class NodeStats(_coconut.NamedTuple("NodeStats", [("nodeStatsNode", 'NodeId'), ("nodeStatsRegisteredNames", 'int'), ("nodeStatsMonitors", 'int'), ("nodeStatsLinks", 'int'), ("nodeStatsProcesses", 'int')])):  #255 (line in Coconut source)
    """
    data NodeStats
    """  #264 (line in Coconut source)


    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('nodeStatsNode', 'nodeStatsRegisteredNames', 'nodeStatsMonitors', 'nodeStatsLinks', 'nodeStatsProcesses')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        nodeStatsNode: NodeId  #255 (line in Coconut source)
        nodeStatsRegisteredNames: int  #255 (line in Coconut source)
        nodeStatsMonitors: int  #255 (line in Coconut source)
        nodeStatsLinks: int  #255 (line in Coconut source)
        nodeStatsProcesses: int  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nodeStatsNode, nodeStatsRegisteredNames, nodeStatsMonitors, nodeStatsLinks, nodeStatsProcesses,) = _coconut.data_field_getters(5)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nodeStatsNode', 'nodeStatsRegisteredNames', 'nodeStatsMonitors', 'nodeStatsLinks', 'nodeStatsProcesses'))  #255 (line in Coconut source)

class ProcessLinkException(Exception):  #267 (line in Coconut source)
    """
    data ProcessLinkException = ProcessLinkException ProcessId DiedReason
    -- a process that this one is linked to has ended
    """  #271 (line in Coconut source)

    def __init__(self, pid: ProcessId, reason: DiedReason) -> None:  #273 (line in Coconut source)
        super().__init__(pid, reason)  #274 (line in Coconut source)
        self.pid = pid  # NOQA (initialization)  #275 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #276 (line in Coconut source)


    def __str__(self) -> str:  #278 (line in Coconut source)
        return f"{self.pid.__show__()} ended: {self.reason}"  #278 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #278 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #278 (line in Coconut source)

class NodeLinkException(Exception):  #281 (line in Coconut source)
    """
    data NodeLinkException = NodeLinkException NodeId DiedReason
    """  #284 (line in Coconut source)

    def __init__(self, nid: NodeId, reason: DiedReason) -> None:  #286 (line in Coconut source)
        super().__init__(nid, reason)  #287 (line in Coconut source)
        self.nid = nid  # NOQA (initialization)  #288 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #289 (line in Coconut source)


    def __str__(self) -> str:  #291 (line in Coconut source)
        return f"{self.nid.__show__()} is gone: {self.reason}"  #291 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #291 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #291 (line in Coconut source)

class PortLinkException(Exception):  #294 (line in Coconut source)
    """
    data PortLinkException = PortLinkException SendPortId DiedReason
    """  #297 (line in Coconut source)

    def __init__(self, cid: SendPortId, reason: DiedReason) -> None:  #299 (line in Coconut source)
        super().__init__(cid, reason)  #300 (line in Coconut source)
        self.cid = cid  # NOQA (initialization)  #301 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #302 (line in Coconut source)


    def __str__(self) -> str:  #304 (line in Coconut source)
        return f"{self.cid.__show__()} is gone: {self.reason}"  #304 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #304 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #304 (line in Coconut source)

class ProcessRegistrationException(Exception):  #307 (line in Coconut source)
    """
    data ProcessRegistrationException = ProcessRegistrationException String (Maybe ProcessId)
    -- a name that's taken, or isn't, and by whom
    """  #311 (line in Coconut source)

    def __init__(self, label: str, owner: Maybe[ProcessId]) -> None:  #313 (line in Coconut source)
        super().__init__(label, owner)  #314 (line in Coconut source)
        self.label = label  # NOQA (initialization)  #315 (line in Coconut source)
        self.owner = owner  # NOQA (initialization)  #316 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (initialization)  #316 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #316 (line in Coconut source)

class ProcessExitException(Exception):  #319 (line in Coconut source)
    """
    data ProcessExitException = ProcessExitException ProcessId Message
    -- another process asked this one to exit
    """  #323 (line in Coconut source)

    def __init__(self, sender: ProcessId, message: Message) -> None:  #325 (line in Coconut source)
        super().__init__(sender, message)  #326 (line in Coconut source)
        self.sender = sender  # NOQA (initialization)  #327 (line in Coconut source)
        self.message = message  # NOQA (initialization)  #328 (line in Coconut source)

    # (Haskell only shows the sender)

    def __str__(self) -> str:  #331 (line in Coconut source)
        return f"exit-from={self.sender.__show__()},reason={self.message.shown()}"  #332 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #332 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #332 (line in Coconut source)

class ProcessKillException(Exception):  #335 (line in Coconut source)
    """
    data ProcessKillException = ProcessKillException ProcessId String
    """  #338 (line in Coconut source)

    def __init__(self, sender: ProcessId, reason: str) -> None:  #340 (line in Coconut source)
        super().__init__(sender, reason)  #341 (line in Coconut source)
        self.sender = sender  # NOQA (initialization)  #342 (line in Coconut source)
        self.reason = reason  # NOQA (initialization)  #343 (line in Coconut source)


    def __str__(self) -> str:  #345 (line in Coconut source)
        return f"killed-by={self.sender.__show__()},reason={self.reason}"  #345 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #345 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #345 (line in Coconut source)

class ProcessTerminationException(Exception):  #348 (line in Coconut source)
    """
    data ProcessTerminationException = ProcessTerminationException
    """  #351 (line in Coconut source)


class NodeClosedException(Exception):  #354 (line in Coconut source)
    """
    data NodeClosedException = NodeClosedException NodeId
    """  #357 (line in Coconut source)

    def __init__(self, nid: NodeId) -> None:  #359 (line in Coconut source)
        super().__init__(nid)  #360 (line in Coconut source)
        self.nid = nid  # NOQA (initialization)  #361 (line in Coconut source)


    # What nodes tell each other:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (initialization)  #361 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #361 (line in Coconut source)

class _coconut_union_ProcessSignal(_coconut.union_base):  #367 (line in Coconut source)
    """
    data ProcessSignal
    """  #370 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Link], _coconut.typing.Type[Unlink], _coconut.typing.Type[Monitor], _coconut.typing.Type[Unmonitor], _coconut.typing.Type[Died], _coconut.typing.Type[Spawn], _coconut.typing.Type[WhereIs], _coconut.typing.Type[Register], _coconut.typing.Type[NamedSend], _coconut.typing.Type[LocalSend], _coconut.typing.Type[LocalPortSend], _coconut.typing.Type[Kill], _coconut.typing.Type[Exit], _coconut.typing.Type[GetInfo], _coconut.typing.Type[GetNodeStats], _coconut.typing.Type[SigShutdown]], ...]]'  #367 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ProcessSignal]]'  #367 (line in Coconut source)
    else:  #367 (line in Coconut source)
        _coconut_union_variants = ('Link', 'Unlink', 'Monitor', 'Unmonitor', 'Died', 'Spawn', 'WhereIs', 'Register', 'NamedSend', 'LocalSend', 'LocalPortSend', 'Kill', 'Exit', 'GetInfo', 'GetNodeStats', 'SigShutdown')  #367 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ProcessSignal = _coconut.class_named(_coconut_py_str('ProcessSignal'))(_coconut_union_ProcessSignal)  #367 (line in Coconut source)
class Link(_coconut_union_ProcessSignal, _coconut.NamedTuple("Link", [("them", 'Identifier')]), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('them',)  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        them: Identifier  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (them,) = _coconut.data_field_getters(1)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('them',))  #371 (line in Coconut source)
class Unlink(_coconut_union_ProcessSignal, _coconut.NamedTuple("Unlink", [("them", 'Identifier')]), _coconut.union_variant):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('them',)  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        them: Identifier  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (them,) = _coconut.data_field_getters(1)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('them',))  #372 (line in Coconut source)
class Monitor(_coconut_union_ProcessSignal, _coconut.NamedTuple("Monitor", [("ref", 'MonitorRef')]), _coconut.union_variant):  #373 (line in Coconut source)
    __slots__ = ()  #373 (line in Coconut source)
    _coconut_is_data = True  #373 (line in Coconut source)
    __match_args__ = ('ref',)  #373 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #373 (line in Coconut source)
    def __eq__(self, other):  #373 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #373 (line in Coconut source)
    def __hash__(self):  #373 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #373 (line in Coconut source)
    if not TYPE_CHECKING:  #373 (line in Coconut source)
        ref: MonitorRef  #373 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #373 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #373 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #373 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #373 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #373 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #373 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #373 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #373 (line in Coconut source)
class Unmonitor(_coconut_union_ProcessSignal, _coconut.NamedTuple("Unmonitor", [("ref", 'MonitorRef')]), _coconut.union_variant):  #374 (line in Coconut source)
    __slots__ = ()  #374 (line in Coconut source)
    _coconut_is_data = True  #374 (line in Coconut source)
    __match_args__ = ('ref',)  #374 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #374 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #374 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #374 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #374 (line in Coconut source)
    def __eq__(self, other):  #374 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #374 (line in Coconut source)
    def __hash__(self):  #374 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #374 (line in Coconut source)
    if not TYPE_CHECKING:  #374 (line in Coconut source)
        ref: MonitorRef  #374 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #374 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #374 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #374 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #374 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #374 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #374 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #374 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #374 (line in Coconut source)
class Died(_coconut_union_ProcessSignal, _coconut.NamedTuple("Died", [("them", 'Identifier'), ("reason", 'DiedReason')]), _coconut.union_variant):  #375 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    _coconut_is_data = True  #375 (line in Coconut source)
    __match_args__ = ('them', 'reason')  #375 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #375 (line in Coconut source)
    def __eq__(self, other):  #375 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #375 (line in Coconut source)
    def __hash__(self):  #375 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #375 (line in Coconut source)
    if not TYPE_CHECKING:  #375 (line in Coconut source)
        them: Identifier  #375 (line in Coconut source)
        reason: DiedReason  #375 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #375 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #375 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #375 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #375 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #375 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (them, reason,) = _coconut.data_field_getters(2)  #375 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #375 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('them', 'reason'))  #375 (line in Coconut source)
class Spawn(_coconut_union_ProcessSignal, _coconut.NamedTuple("Spawn", [("program", 'Closure[T.Any]'), ("ref", 'SpawnRef')]), _coconut.union_variant):  #376 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('program', 'ref')  #376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        program: Closure[T.Any]  #376 (line in Coconut source)
        ref: SpawnRef  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program, ref,) = _coconut.data_field_getters(2)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program', 'ref'))  #376 (line in Coconut source)
class WhereIs(_coconut_union_ProcessSignal, _coconut.NamedTuple("WhereIs", [("label", 'str')]), _coconut.union_variant):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('label',)  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        label: str  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label',))  #377 (line in Coconut source)
class Register(_coconut_union_ProcessSignal, _coconut.NamedTuple("Register", [("label", 'str'), ("nid", 'NodeId'), ("pid", 'Maybe[ProcessId]'), ("force", 'bool')]), _coconut.union_variant):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('label', 'nid', 'pid', 'force')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        label: str  #378 (line in Coconut source)
        nid: NodeId  #378 (line in Coconut source)
        pid: Maybe[ProcessId]  #378 (line in Coconut source)
        force: bool  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, nid, pid, force,) = _coconut.data_field_getters(4)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'nid', 'pid', 'force'))  #378 (line in Coconut source)
class NamedSend(_coconut_union_ProcessSignal, _coconut.NamedTuple("NamedSend", [("label", 'str'), ("message", 'Message')]), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('label', 'message')  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        label: str  #379 (line in Coconut source)
        message: Message  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label, message,) = _coconut.data_field_getters(2)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label', 'message'))  #379 (line in Coconut source)
class LocalSend(_coconut_union_ProcessSignal, _coconut.NamedTuple("LocalSend", [("pid", 'ProcessId'), ("message", 'Message')]), _coconut.union_variant):  #380 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    _coconut_is_data = True  #380 (line in Coconut source)
    __match_args__ = ('pid', 'message')  #380 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #380 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #380 (line in Coconut source)
    def __eq__(self, other):  #380 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #380 (line in Coconut source)
    def __hash__(self):  #380 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #380 (line in Coconut source)
    if not TYPE_CHECKING:  #380 (line in Coconut source)
        pid: ProcessId  #380 (line in Coconut source)
        message: Message  #380 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #380 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #380 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #380 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #380 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #380 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, message,) = _coconut.data_field_getters(2)  #380 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #380 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'message'))  #380 (line in Coconut source)
class LocalPortSend(_coconut_union_ProcessSignal, _coconut.NamedTuple("LocalPortSend", [("cid", 'SendPortId'), ("message", 'Message')]), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('cid', 'message')  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        cid: SendPortId  #381 (line in Coconut source)
        message: Message  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cid, message,) = _coconut.data_field_getters(2)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cid', 'message'))  #381 (line in Coconut source)
class Kill(_coconut_union_ProcessSignal, _coconut.NamedTuple("Kill", [("pid", 'ProcessId'), ("reason", 'str')]), _coconut.union_variant):  #382 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('pid', 'reason')  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        pid: ProcessId  #382 (line in Coconut source)
        reason: str  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, reason,) = _coconut.data_field_getters(2)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'reason'))  #382 (line in Coconut source)
class Exit(_coconut_union_ProcessSignal, _coconut.NamedTuple("Exit", [("pid", 'ProcessId'), ("message", 'Message')]), _coconut.union_variant):  #383 (line in Coconut source)
    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ('pid', 'message')  #383 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        pid: ProcessId  #383 (line in Coconut source)
        message: Message  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid, message,) = _coconut.data_field_getters(2)  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid', 'message'))  #383 (line in Coconut source)
class GetInfo(_coconut_union_ProcessSignal, _coconut.NamedTuple("GetInfo", [("pid", 'ProcessId')]), _coconut.union_variant):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('pid',)  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        pid: ProcessId  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pid,) = _coconut.data_field_getters(1)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pid',))  #384 (line in Coconut source)
class GetNodeStats(_coconut_union_ProcessSignal, _coconut.NamedTuple("GetNodeStats", [("nid", 'NodeId')]), _coconut.union_variant):  #385 (line in Coconut source)
    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('nid',)  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        nid: NodeId  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nid,) = _coconut.data_field_getters(1)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nid',))  #385 (line in Coconut source)
class SigShutdown(_coconut_union_ProcessSignal, _coconut.collections.namedtuple("SigShutdown", ()), _coconut.union_variant):  #386 (line in Coconut source)
    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ()  #386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)



if TYPE_CHECKING:  #367 (line in Coconut source)
    ProcessSignal: _coconut.typing.TypeAlias = Link | Unlink | Monitor | Unmonitor | Died | Spawn | WhereIs | Register | NamedSend | LocalSend | LocalPortSend | Kill | Exit | GetInfo | GetNodeStats | SigShutdown  #367 (line in Coconut source)
else:  #367 (line in Coconut source)
    _coconut_union_ProcessSignal.__union_variants__ = (Link, Unlink, Monitor, Unmonitor, Died, Spawn, WhereIs, Register, NamedSend, LocalSend, LocalPortSend, Kill, Exit, GetInfo, GetNodeStats, SigShutdown)  #367 (line in Coconut source)
    _coconut_union_ProcessSignal.__union__ = _coconut_union_ProcessSignal  #367 (line in Coconut source)
    ProcessSignal = _coconut_union_ProcessSignal  #367 (line in Coconut source)

class NCMsg(_coconut.NamedTuple("NCMsg", [("ctrlMsgSender", 'Identifier'), ("ctrlMsgSignal", 'ProcessSignal')])):  #389 (line in Coconut source)
    """
    data NCMsg = NCMsg {ctrlMsgSender :: Identifier, ctrlMsgSignal :: ProcessSignal}
    """  #392 (line in Coconut source)


    # Nodes and processes:


    # (the processes, how many there have been, the number that tells its processes
    #  from those of a node that had the same address before, and the connections
    #  from something here to something elsewhere, with whether it's opened again if
    #  it's lost)
    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ('ctrlMsgSender', 'ctrlMsgSignal')  #389 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        ctrlMsgSender: Identifier  #389 (line in Coconut source)
        ctrlMsgSignal: ProcessSignal  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ctrlMsgSender, ctrlMsgSignal,) = _coconut.data_field_getters(2)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ctrlMsgSender', 'ctrlMsgSignal'))  #389 (line in Coconut source)

class NodeState(_coconut.NamedTuple("NodeState", [("localProcesses", 'T.Mapping[LocalProcessId, LocalProcess]'), ("localPidCounter", 'int'), ("localPidUnique", 'int'), ("localConnections", 'T.Mapping[(_coconut.typing.Tuple[Identifier, Identifier]), (_coconut.typing.Tuple[Connection, bool])]')])):  #402 (line in Coconut source)
    __slots__ = ()  #402 (line in Coconut source)
    _coconut_is_data = True  #402 (line in Coconut source)
    __match_args__ = ('localProcesses', 'localPidCounter', 'localPidUnique', 'localConnections')  #402 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #402 (line in Coconut source)
    def __eq__(self, other):  #402 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #402 (line in Coconut source)
    def __hash__(self):  #402 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #402 (line in Coconut source)
    if not TYPE_CHECKING:  #402 (line in Coconut source)
        localProcesses: T.Mapping[LocalProcessId, LocalProcess]  #402 (line in Coconut source)
        localPidCounter: int  #402 (line in Coconut source)
        localPidUnique: int  #402 (line in Coconut source)
        localConnections: T.Mapping[(_coconut.typing.Tuple[Identifier, Identifier]), (_coconut.typing.Tuple[Connection, bool])]  #402 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #402 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #402 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #402 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #402 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #402 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localProcesses, localPidCounter, localPidUnique, localConnections,) = _coconut.data_field_getters(4)  #402 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #402 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localProcesses', 'localPidCounter', 'localPidUnique', 'localConnections'))  #402 (line in Coconut source)


class LocalNode(_coconut.NamedTuple("LocalNode", [("localNodeId", 'NodeId'), ("localEndPoint", 'EndPoint'), ("localState", 'TVar[_coconut.typing.Optional[NodeState]]'), ("localCtrlChan", '_queue.SimpleQueue[NCMsg]'), ("remoteTable", 'RemoteTable')])):  #410 (line in Coconut source)
    """
    data LocalNode
    """  #419 (line in Coconut source)

    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('localNodeId', 'localEndPoint', 'localState', 'localCtrlChan', 'remoteTable')  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        localNodeId: NodeId  #410 (line in Coconut source)
        localEndPoint: EndPoint  #410 (line in Coconut source)
        localState: TVar[_coconut.typing.Optional[NodeState]]  #410 (line in Coconut source)
        localCtrlChan: _queue.SimpleQueue[NCMsg]  #410 (line in Coconut source)
        remoteTable: RemoteTable  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localNodeId, localEndPoint, localState, localCtrlChan, remoteTable,) = _coconut.data_field_getters(5)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

    def __repr__(self) -> str:  #421 (line in Coconut source)
        return f"<LocalNode {self.localNodeId.__show__()}>"  #421 (line in Coconut source)


    # (its messages, those that it didn't want yet, a number for whatever needs one,
    #  and the back ends of its channels' queues, as long as it can read them)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localNodeId', 'localEndPoint', 'localState', 'localCtrlChan', 'remoteTable'))  #421 (line in Coconut source)

class LocalProcess(_coconut.NamedTuple("LocalProcess", [("processQueue", 'TQueue[Message]'), ("processOld", 'T.List[Message]'), ("processId", 'ProcessId'), ("processCounter", 'TVar[int]'), ("processChannels", '_weakref.WeakValueDictionary[int, TVar[T.Any]]'), ("processThread", 'ThreadId'), ("processNode", 'LocalNode')])):  #426 (line in Coconut source)
    """
    data LocalProcess
    """  #437 (line in Coconut source)

    __slots__ = ()  #426 (line in Coconut source)
    _coconut_is_data = True  #426 (line in Coconut source)
    __match_args__ = ('processQueue', 'processOld', 'processId', 'processCounter', 'processChannels', 'processThread', 'processNode')  #426 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #426 (line in Coconut source)
    if not TYPE_CHECKING:  #426 (line in Coconut source)
        processQueue: TQueue[Message]  #426 (line in Coconut source)
        processOld: T.List[Message]  #426 (line in Coconut source)
        processId: ProcessId  #426 (line in Coconut source)
        processCounter: TVar[int]  #426 (line in Coconut source)
        processChannels: _weakref.WeakValueDictionary[int, TVar[T.Any]]  #426 (line in Coconut source)
        processThread: ThreadId  #426 (line in Coconut source)
        processNode: LocalNode  #426 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #426 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #426 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #426 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #426 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (processQueue, processOld, processId, processCounter, processChannels, processThread, processNode,) = _coconut.data_field_getters(7)  #426 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #426 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #439 (line in Coconut source)
        return self is other  #439 (line in Coconut source)

    def __hash__(self) -> int:  #440 (line in Coconut source)
        return id(self)  #440 (line in Coconut source)

    def __repr__(self) -> str:  #441 (line in Coconut source)
        return f"<LocalProcess {self.processId.__show__()}>"  #441 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('processQueue', 'processOld', 'processId', 'processCounter', 'processChannels', 'processThread', 'processNode'))  #441 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #444 (line in Coconut source)
if TYPE_CHECKING:  #444 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.typing.Tuple['ReaderT[LocalProcess, IO, _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #444 (line in Coconut source)
        __match_args__ = ('unProcess',)  #444 (line in Coconut source)
        def __new__(cls, unProcess: 'ReaderT[LocalProcess, IO, _coconut_typevar_A_2]'):  #444 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #444 (line in Coconut source)
        @_coconut.property  #444 (line in Coconut source)
        def unProcess(self) -> 'ReaderT[LocalProcess, IO, _coconut_typevar_A_2]':  #444 (line in Coconut source)
            raise _coconut.NotImplementedError()  #444 (line in Coconut source)
else:  #444 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.NamedTuple("Process", [("unProcess", 'ReaderT[LocalProcess, IO, _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #444 (line in Coconut source)
        __slots__ = ()  #444 (line in Coconut source)
class Process(_coconut_data_fields_Process[_coconut_typevar_A_2], MonadNewtype[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #444 (line in Coconut source)
    """
    newtype Process a
    -- a program that has a mailbox, and an address that anybody can send to. In
    --  a do block, liftIO(io) runs an IO action
    """  #449 (line in Coconut source)

    __slots__ = ()  #444 (line in Coconut source)
    _coconut_is_data = True  #444 (line in Coconut source)
    __match_args__ = ('unProcess',)  #444 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #444 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #444 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #444 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #444 (line in Coconut source)
    def __eq__(self, other):  #444 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #444 (line in Coconut source)
    def __hash__(self):  #444 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #444 (line in Coconut source)
    if not TYPE_CHECKING:  #444 (line in Coconut source)
        unProcess: ReaderT[LocalProcess, IO, _coconut_typevar_A_2]  #444 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #444 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #444 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #444 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #444 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #444 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unProcess,) = _coconut.data_field_getters(1)  #444 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #444 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #444 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #444 (line in Coconut source)
        __iter_getitem__ = None  #444 (line in Coconut source)

    def __repr__(self) -> str:  #451 (line in Coconut source)
        return "<Process>"  #451 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unProcess',))  #451 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #454 (line in Coconut source)

def withProcess(func: _coconut.typing.Callable[[LocalProcess], IO[_coconut_typevar_A_3]]) -> Process[_coconut_typevar_A_3]:  #454 (line in Coconut source)
    """An action that uses the process that it's in."""  #455 (line in Coconut source)
    return Process(ReaderT(func))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcess)  #454 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #459 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def runLocalProcess(lproc: LocalProcess, proc: Process[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #459 (line in Coconut source)
    """
    runLocalProcess :: LocalProcess -> Process a -> IO a
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(Process.resolve(proc).unProcess, lproc)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLocalProcess)  #459 (line in Coconut source)


__all__ = [  #466 (line in Coconut source)
    "NodeId",  #467 (line in Coconut source)
    "LocalProcessId",  #468 (line in Coconut source)
    "ProcessId",  #469 (line in Coconut source)
    "SendPortId",  #470 (line in Coconut source)
    "Identifier",  #471 (line in Coconut source)
    "nodeOf",  #472 (line in Coconut source)
    "nullProcessId",  #473 (line in Coconut source)
    "impliesDeathOf",  #474 (line in Coconut source)
    "Message",  #475 (line in Coconut source)
    "EncodedMessage",  #476 (line in Coconut source)
    "UnencodedMessage",  #477 (line in Coconut source)
    "createMessage",  #478 (line in Coconut source)
    "isEncoded",  #479 (line in Coconut source)
    "messageToPayload",  #480 (line in Coconut source)
    "payloadToMessage",  #481 (line in Coconut source)
    "SendPort",  #482 (line in Coconut source)
    "ReceivePort",  #483 (line in Coconut source)
    "DiedReason",  #484 (line in Coconut source)
    "DiedNormal",  #485 (line in Coconut source)
    "DiedException",  #486 (line in Coconut source)
    "DiedDisconnect",  #487 (line in Coconut source)
    "DiedNodeDown",  #488 (line in Coconut source)
    "DiedUnknownId",  #489 (line in Coconut source)
    "MonitorRef",  #490 (line in Coconut source)
    "ProcessMonitorNotification",  #491 (line in Coconut source)
    "NodeMonitorNotification",  #492 (line in Coconut source)
    "PortMonitorNotification",  #493 (line in Coconut source)
    "DidUnmonitor",  #494 (line in Coconut source)
    "DidUnlink",  #495 (line in Coconut source)
    "SpawnRef",  #496 (line in Coconut source)
    "DidSpawn",  #497 (line in Coconut source)
    "WhereIsReply",  #498 (line in Coconut source)
    "RegisterReply",  #499 (line in Coconut source)
    "SayMessage",  #500 (line in Coconut source)
    "ProcessInfo",  #501 (line in Coconut source)
    "ProcessInfoNone",  #502 (line in Coconut source)
    "NodeStats",  #503 (line in Coconut source)
    "ProcessLinkException",  #504 (line in Coconut source)
    "NodeLinkException",  #505 (line in Coconut source)
    "PortLinkException",  #506 (line in Coconut source)
    "ProcessRegistrationException",  #507 (line in Coconut source)
    "ProcessExitException",  #508 (line in Coconut source)
    "ProcessKillException",  #509 (line in Coconut source)
    "ProcessTerminationException",  #510 (line in Coconut source)
    "NodeClosedException",  #511 (line in Coconut source)
    "ProcessSignal",  #512 (line in Coconut source)
    "Link",  #513 (line in Coconut source)
    "Unlink",  #514 (line in Coconut source)
    "Monitor",  #515 (line in Coconut source)
    "Unmonitor",  #516 (line in Coconut source)
    "Died",  #517 (line in Coconut source)
    "Spawn",  #518 (line in Coconut source)
    "WhereIs",  #519 (line in Coconut source)
    "Register",  #520 (line in Coconut source)
    "NamedSend",  #521 (line in Coconut source)
    "LocalSend",  #522 (line in Coconut source)
    "LocalPortSend",  #523 (line in Coconut source)
    "Kill",  #524 (line in Coconut source)
    "Exit",  #525 (line in Coconut source)
    "GetInfo",  #526 (line in Coconut source)
    "GetNodeStats",  #527 (line in Coconut source)
    "SigShutdown",  #528 (line in Coconut source)
    "NCMsg",  #529 (line in Coconut source)
    "NodeState",  #530 (line in Coconut source)
    "LocalNode",  #531 (line in Coconut source)
    "LocalProcess",  #532 (line in Coconut source)
    "Process",  #533 (line in Coconut source)
    "withProcess",  #534 (line in Coconut source)
    "runLocalProcess"]  #535 (line in Coconut source)
