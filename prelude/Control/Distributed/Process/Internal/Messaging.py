#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2524d0e5

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Internal/Messaging.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Internal.Messaging: sending things between nodes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #12 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Died  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import DiedDisconnect  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Identifier  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import impliesDeathOf  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import LocalNode  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Message  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import messageToPayload  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import EncodedMessage  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import UnencodedMessage  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NCMsg  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import nodeOf  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeClosedException  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeId  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import NodeState  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import payloadToMessage  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import ProcessSignal  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Process  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import withProcess  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import encode  #33 (line in Coconut source)
from prelude.Control.Exception import mask_  #34 (line in Coconut source)
from prelude.Control.Exception import onException  #34 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #35 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #35 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #35 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #35 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #35 (line in Coconut source)
from prelude.Data.Either import isRight  #36 (line in Coconut source)
from prelude.Network.Transport import Connection  #37 (line in Coconut source)
from prelude.Network.Transport import defaultConnectHints  #37 (line in Coconut source)
from prelude.Network.Transport import ReliableOrdered  #37 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def withValidState(node: LocalNode, func: _coconut.typing.Callable[[NodeState], STM[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #40 (line in Coconut source)
    """
    withValidLocalState :: LocalNode -> (ValidLocalNodeState -> IO r) -> IO r
    -- unless it has been closed
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(readTVar(node.localState).__bind__(  #45 (line in Coconut source)
        lambda state: throwSTM(NodeClosedException(node.localNodeId)) if state is None  #46 (line in Coconut source)
        else func(state)))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withValidState)  #40 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def tellNode(node: LocalNode, msg: NCMsg) -> IO[Unit]:  #51 (line in Coconut source)
    """Tell a node's controller, in this program."""  #52 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: node.localCtrlChan.put(msg) or ())  #53 (line in Coconut source)


# Messages inside of signals are encoded by themselves, since a node can pass
# them on without knowing what's in them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tellNode)  #51 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _packed(x: T.Any) -> T.Any:  #60 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, UnencodedMessage, 'UnencodedMessage', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut.isinstance(x, UnencodedMessage):  #62 (line in Coconut source)
            msg = x  #62 (line in Coconut source)
            return EncodedMessage(messageToPayload(msg))  #62 (line in Coconut source)
        return x  #63 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #60 (line in Coconut source)
    def _packed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UnencodedMessage if TYPE_CHECKING or _coconut_type(UnencodedMessage) is _coconut_type else _coconut_checkable(UnencodedMessage)):  #62 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_0  #62 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, UnencodedMessage, 'UnencodedMessage', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #62 (line in Coconut source)
                        _coconut_match_check_0 = None  #62 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, UnencodedMessage, 'UnencodedMessage', 1, ())  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #62 (line in Coconut source)

                return _coconut_tail_call_of(EncodedMessage)(messageToPayload(msg))  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return x  #63 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _packed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def _unpacked(x: T.Any) -> T.Any:  #66 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, EncodedMessage, 'EncodedMessage', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        if _coconut.isinstance(x, EncodedMessage):  #68 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(EncodedMessage)(x))[0]  #68 (line in Coconut source)
            return payloadToMessage(bs)  #68 (line in Coconut source)
        return x  #69 (line in Coconut source)


else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #66 (line in Coconut source)
    def _unpacked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, EncodedMessage if TYPE_CHECKING or _coconut_type(EncodedMessage) is _coconut_type else _coconut_checkable(EncodedMessage)):  #68 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, EncodedMessage, 'EncodedMessage', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_4[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #68 (line in Coconut source)
                        _coconut_match_check_1 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_3, EncodedMessage, 'EncodedMessage', 1, ())  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #68 (line in Coconut source)

                return _coconut_tail_call_of(payloadToMessage)(bs)  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)

                return x  #69 (line in Coconut source)



        if not _coconut_match_check_1:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unpacked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #66 (line in Coconut source)




@_coconut_tco  #72 (line in Coconut source)
def mapSignal(func: _coconut.typing.Callable[[T.Any], T.Any], msg: NCMsg) -> NCMsg:  #72 (line in Coconut source)
    _coconut_where_sender_0, _coconut_where_signal_0 = msg  #79 (line in Coconut source)


    return _coconut_tail_call_of(NCMsg)(  #73 (line in Coconut source)
        _coconut_where_sender_0,  #74 (line in Coconut source)
        T.cast(  #75 (line in Coconut source)
            ProcessSignal, makedata(type(_coconut_where_signal_0), *map(func, tuple.__iter__(_coconut_where_signal_0)))))  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSignal)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def arrivedSignal(msg: NCMsg) -> NCMsg:  #82 (line in Coconut source)
    return _coconut_tail_call_of(mapSignal)(_unpacked, msg)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrivedSignal)  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def sendToNode(node: LocalNode, nid: NodeId, msg: NCMsg) -> IO[Unit]:  #85 (line in Coconut source)
    """Tell a node's controller, wherever that is."""  #86 (line in Coconut source)
    if nid == node.localNodeId:  #87 (line in Coconut source)
        return _coconut_tail_call_of(tellNode)(node, msg)  #87 (line in Coconut source)
    return _coconut_tail_call_of(sendPayload)(  #87 (line in Coconut source)
        node, node.localNodeId, nid, True, encode(mapSignal(_packed, msg)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendToNode)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def sendMessage(  #92 (line in Coconut source)
    node: LocalNode,  #93 (line in Coconut source)
    us: Identifier,  #94 (line in Coconut source)
    them: Identifier,  #95 (line in Coconut source)
    again: bool,  #96 (line in Coconut source)
    msg: Message  #97 (line in Coconut source)
    ) -> IO[Unit]:  #98 (line in Coconut source)
    """
    sendMessage :: Serializable a => LocalNode -> Identifier -> Identifier -> ImplicitReconnect -> a -> IO ()
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(sendPayload)(node, us, them, again, messageToPayload(msg))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMessage)  #92 (line in Coconut source)


@do  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
async def sendPayload(  #106 (line in Coconut source)
    node: LocalNode,  #107 (line in Coconut source)
    us: Identifier,  #108 (line in Coconut source)
    them: Identifier,  #109 (line in Coconut source)
    again: bool,  #110 (line in Coconut source)
    payload: bytes  #111 (line in Coconut source)
    ) -> IO[Unit]:  #112 (line in Coconut source)
    """
    sendPayload :: LocalNode -> Identifier -> Identifier -> ImplicitReconnect -> [ByteString] -> IO ()
    -- if it can't be sent, the other node counts as gone
    """  #116 (line in Coconut source)
    conn = await _connection(node, us, them, again)  #117 (line in Coconut source)
    sent = await _send_on(conn, payload)  #118 (line in Coconut source)
    return (  #119 (line in Coconut source)
        pure(())  #120 (line in Coconut source)
        if sent  #121 (line in Coconut source)
        else tellNode(node, NCMsg(them, Died(nodeOf(them), DiedDisconnect()))))  #122 (line in Coconut source)



if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def _send_on(conn: Maybe[Connection], payload: bytes) -> IO[bool]:  #126 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        if _coconut.isinstance(conn, Just):  #128 (line in Coconut source)
            _coconut_case_conn_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(conn))[0]  #128 (line in Coconut source)
            return _coconut_case_conn_0.send([payload,]).__fmap__(isRight)  #128 (line in Coconut source)
        return pure(False)  #129 (line in Coconut source)


else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_match_params('1 conn, payload', {"conn": 'Maybe[Connection]', "payload": 'bytes', "return": 'IO[bool]'})  #126 (line in Coconut source)
    def _send_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("payload" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("payload")  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #128 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_7  #128 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_conn = _coconut_match_temp_8[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #128 (line in Coconut source)
                        _coconut_match_check_2 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #128 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #128 (line in Coconut source)

                return _coconut_tail_call_of(conn.send([payload,]).__fmap__)(isRight)  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2:  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)

                return _coconut_tail_call_of(pure)(False)  #129 (line in Coconut source)



        if not _coconut_match_check_2:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _send_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #126 (line in Coconut source)




@do  #132 (line in Coconut source)
@_coconut_lazy_annotated  #133 (line in Coconut source)
async def _connection(  #133 (line in Coconut source)
    node: LocalNode,  #134 (line in Coconut source)
    us: Identifier,  #135 (line in Coconut source)
    them: Identifier,  #136 (line in Coconut source)
    again: bool  #137 (line in Coconut source)
    ) -> IO[Maybe[Connection]]:  #138 (line in Coconut source)
    state = await withValidState(node, STM.__pure__)  #139 (line in Coconut source)
    if (us, them) in state.localConnections:  #140 (line in Coconut source)
        return pure(Just(state.localConnections[us, them][0]))  #141 (line in Coconut source)
    return mask_(_new_connection(node, us, them, again))  #142 (line in Coconut source)



@do  #145 (line in Coconut source)
@_coconut_lazy_annotated  #146 (line in Coconut source)
async def _new_connection(  #146 (line in Coconut source)
    node: LocalNode,  #147 (line in Coconut source)
    us: Identifier,  #148 (line in Coconut source)
    them: Identifier,  #149 (line in Coconut source)
    again: bool  #150 (line in Coconut source)
    ) -> IO[Maybe[Connection]]:  #151 (line in Coconut source)
    made = await node.localEndPoint.connect(  #152 (line in Coconut source)
        nodeOf(them).nodeAddress, ReliableOrdered(), defaultConnectHints)  #153 (line in Coconut source)
    if not (isinstance)(made, Right):  #155 (line in Coconut source)
        return pure(nothing)  #156 (line in Coconut source)
    conn = made.x  #157 (line in Coconut source)
    # (the first message on a connection says who it's for)
    said = await ((onException)(conn.send([encode(them),]), conn.close))  #159 (line in Coconut source)
    if not (isinstance)(said, Right):  #160 (line in Coconut source)
        return pure(nothing)  #161 (line in Coconut source)
    kept = await withValidState(node, lambda state: _keep(node, us, them, again, conn, state))  #162 (line in Coconut source)
    return pure(Just(kept)) if kept is conn else conn.close.__fmap__(const(Just(kept)))  #163 (line in Coconut source)



@_coconut_tco  #166 (line in Coconut source)
def _keep(  #166 (line in Coconut source)
    node: LocalNode,  #167 (line in Coconut source)
    us: Identifier,  #168 (line in Coconut source)
    them: Identifier,  #169 (line in Coconut source)
    again: bool,  #170 (line in Coconut source)
    conn: Connection,  #171 (line in Coconut source)
    state: NodeState  #172 (line in Coconut source)
    ) -> STM[Connection]:  #173 (line in Coconut source)
    """Remember a connection, unless another thread has made one in the meantime."""  #174 (line in Coconut source)
    _coconut_where_known_0 = state.localConnections  #181 (line in Coconut source)


    if (us, them) in _coconut_where_known_0:  #175 (line in Coconut source)
        return _coconut_tail_call_of(STM.__pure__)(_coconut_where_known_0[us, them][0])  #175 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar(  #175 (line in Coconut source)
        node.localState,  #176 (line in Coconut source)
        state._replace(  #177 (line in Coconut source)
            localConnections=frozendict({**_coconut_where_known_0, (us, them): (conn, again)}))  #178 (line in Coconut source)
        ).__fmap__)(const(conn))  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep)  #166 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def closeConnections(  #184 (line in Coconut source)
    node: LocalNode,  #185 (line in Coconut source)
    choose: _coconut.typing.Callable[[(_coconut.typing.Tuple[Identifier, Identifier]), bool], bool]  #186 (line in Coconut source)
    ) -> IO[Unit]:  #187 (line in Coconut source)
    """Close some of the connections from here, in the background, and forget them."""  #188 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(atomically(_forget(node, choose)).__bind__(  #189 (line in Coconut source)
        lambda conns: forkIO(mapM_(((lambda _coconut_obj: _coconut_obj.close) if TYPE_CHECKING else _coconut.operator.attrgetter("close")), conns)).__fmap__(const(())) if conns else pure(())))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeConnections)  #184 (line in Coconut source)


@do  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
async def _forget(  #195 (line in Coconut source)
    node: LocalNode,  #196 (line in Coconut source)
    choose: _coconut.typing.Callable[[(_coconut.typing.Tuple[Identifier, Identifier]), bool], bool]  #197 (line in Coconut source)
    ) -> STM[T.List[Connection]]:  #198 (line in Coconut source)
    state = await readTVar(node.localState)  #199 (line in Coconut source)
    if state is None:  #200 (line in Coconut source)
        return pure([])  #201 (line in Coconut source)
    chosen = {  #202 (line in Coconut source)
        ends: conn  #203 (line in Coconut source)
        for ends, (conn, again) in state.localConnections.items()  #204 (line in Coconut source)
        if choose(ends, again)}  #205 (line in Coconut source)
    await writeTVar(node.localState, state._replace(localConnections=frozendict(  #207 (line in Coconut source)
        ((ends, conn)  #208 (line in Coconut source)
        for ends, conn in state.localConnections.items()  #209 (line in Coconut source)
        if ends not in chosen))))  #210 (line in Coconut source)
    return pure(list(chosen.values()))  #212 (line in Coconut source)



@_coconut_tco  #215 (line in Coconut source)
def disconnect(node: LocalNode, us: Identifier, them: Identifier) -> IO[Unit]:  #215 (line in Coconut source)
    """
    disconnect :: LocalNode -> Identifier -> Identifier -> IO ()
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(closeConnections)(node, lambda ends, _: ends == (us, them))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disconnect)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def closeImplicitReconnections(node: LocalNode, them: Identifier) -> IO[Unit]:  #222 (line in Coconut source)
    """
    closeImplicitReconnections :: LocalNode -> Identifier -> IO ()
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(closeConnections)(node, lambda ends, again: again and (impliesDeathOf)(them, ends[1]))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closeImplicitReconnections)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def sendCtrlMsg(nid: Maybe[NodeId], signal: ProcessSignal) -> Process[Unit]:  #229 (line in Coconut source)
    """
    sendCtrlMsg :: Maybe NodeId -> ProcessSignal -> Process ()
    -- to some node, or by way of this one
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(withProcess)(lambda lproc: sendToNode(  #234 (line in Coconut source)
        lproc.processNode,  #235 (line in Coconut source)
        nid.x if (isinstance)(nid, Just) else lproc.processNode.localNodeId,  #236 (line in Coconut source)
        NCMsg(lproc.processId, signal)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendCtrlMsg)  #229 (line in Coconut source)


__all__ = [  #241 (line in Coconut source)
    "withValidState",  #242 (line in Coconut source)
    "tellNode",  #243 (line in Coconut source)
    "mapSignal",  #244 (line in Coconut source)
    "arrivedSignal",  #245 (line in Coconut source)
    "sendToNode",  #246 (line in Coconut source)
    "sendMessage",  #247 (line in Coconut source)
    "sendPayload",  #248 (line in Coconut source)
    "closeConnections",  #249 (line in Coconut source)
    "disconnect",  #250 (line in Coconut source)
    "closeImplicitReconnections",  #251 (line in Coconut source)
    "sendCtrlMsg"]  #252 (line in Coconut source)
