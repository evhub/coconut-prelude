#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e120dc2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../../prelude-source/Control/Distributed/Process/ManagedProcess/Server/Restricted.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.ManagedProcess.Server.Restricted: handlers that
only change the server's state, in a monad of their own that can't do much else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-5])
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

from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #9 (line in Coconut source)
from prelude.Control.Distributed.Process import say as _say  #10 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #11 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import AnyDelay  #12 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import TimeInterval  #12 (line in Coconut source)
import prelude.Control.Distributed.Process.ManagedProcess.Server as _Server  #13 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Dispatcher  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ExitSignalDispatcher  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import NoReply  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessAction  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessContinue  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessHibernate  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessReply  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessStop  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessTimeout  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ReplyWith  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server import Condition  #26 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #28 (line in Coconut source)
from prelude.typevars import TypeForm  #29 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_RestrictedProcess(_coconut.typing.Tuple['StateT[_coconut_typevar_S_0, Process, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('unRestricted',)  #32 (line in Coconut source)
        def __new__(cls, unRestricted: 'StateT[_coconut_typevar_S_0, Process, _coconut_typevar_A_0]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def unRestricted(self) -> 'StateT[_coconut_typevar_S_0, Process, _coconut_typevar_A_0]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_RestrictedProcess(_coconut.NamedTuple("RestrictedProcess", [("unRestricted", 'StateT[_coconut_typevar_S_0, Process, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class RestrictedProcess(_coconut_data_fields_RestrictedProcess[_coconut_typevar_S_0, _coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    newtype RestrictedProcess s a
    """  #35 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('unRestricted',)  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        unRestricted: StateT[_coconut_typevar_S_0, Process, _coconut_typevar_A_0]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unRestricted,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #32 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #32 (line in Coconut source)
        __iter_getitem__ = None  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unRestricted',))  #32 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #38 (line in Coconut source)
    """
    data Result a = Reply a | Timeout Delay a | Hibernate TimeInterval a | Stop ExitReason
    """  #41 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('Reply', 'Timeout', 'Hibernate', 'Stop')  #38 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #38 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Reply(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __match_args__ = ('result',)  #42 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_1'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_1':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Reply(_coconut.NamedTuple("Reply", [("result", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Reply(_coconut_union_Result[_coconut_typevar_A_1], _coconut_data_fields_Reply[_coconut_typevar_A_1], _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('result',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        result: _coconut_typevar_A_1  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Timeout(_coconut.typing.Tuple['AnyDelay', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #43 (line in Coconut source)
        __match_args__ = ('delay', 'result')  #43 (line in Coconut source)
        def __new__(cls, delay: 'AnyDelay', result: '_coconut_typevar_A_1'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def delay(self) -> 'AnyDelay':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_1':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Timeout(_coconut.NamedTuple("Timeout", [("delay", 'AnyDelay'), ("result", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Timeout(_coconut_union_Result[_coconut_typevar_A_1], _coconut_data_fields_Timeout[_coconut_typevar_A_1], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('delay', 'result')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        delay: AnyDelay  #43 (line in Coconut source)
        result: _coconut_typevar_A_1  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay, result,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay', 'result'))  #43 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Hibernate(_coconut.typing.Tuple['TimeInterval', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #44 (line in Coconut source)
        __match_args__ = ('interval', 'result')  #44 (line in Coconut source)
        def __new__(cls, interval: 'TimeInterval', result: '_coconut_typevar_A_1'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def interval(self) -> 'TimeInterval':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_1':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Hibernate(_coconut.NamedTuple("Hibernate", [("interval", 'TimeInterval'), ("result", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class Hibernate(_coconut_union_Result[_coconut_typevar_A_1], _coconut_data_fields_Hibernate[_coconut_typevar_A_1], _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('interval', 'result')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        interval: TimeInterval  #44 (line in Coconut source)
        result: _coconut_typevar_A_1  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interval, result,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interval', 'result'))  #44 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_Stop(_coconut.typing.Tuple['ExitReason'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #45 (line in Coconut source)
        __match_args__ = ('reason',)  #45 (line in Coconut source)
        def __new__(cls, reason: 'ExitReason') -> 'Stop[_coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def reason(self) -> 'ExitReason':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_Stop(_coconut.NamedTuple("Stop", [("reason", 'ExitReason')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class Stop(_coconut_union_Result[_coconut_typevar_A_1], _coconut_data_fields_Stop[_coconut_typevar_A_1], _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('reason',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        reason: ExitReason  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #45 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Reply[_coconut_typevar_A_1], Timeout[_coconut_typevar_A_1], Hibernate[_coconut_typevar_A_1], Stop[_coconut_typevar_A_1]]  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Reply, Timeout, Hibernate, Stop)  #38 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #38 (line in Coconut source)
    Result = _coconut_union_Result  #38 (line in Coconut source)

class _coconut_union_RestrictedAction(_coconut.union_base):  #48 (line in Coconut source)
    """
    data RestrictedAction = RestrictedContinue | RestrictedTimeout Delay | RestrictedHibernate TimeInterval | RestrictedStop ExitReason
    """  #51 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RestrictedContinue], _coconut.typing.Type[RestrictedTimeout], _coconut.typing.Type[RestrictedHibernate], _coconut.typing.Type[RestrictedStop]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RestrictedAction]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('RestrictedContinue', 'RestrictedTimeout', 'RestrictedHibernate', 'RestrictedStop')  #48 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RestrictedAction = _coconut.class_named(_coconut_py_str('RestrictedAction'))(_coconut_union_RestrictedAction)  #48 (line in Coconut source)
class RestrictedContinue(_coconut_union_RestrictedAction, _coconut.collections.namedtuple("RestrictedContinue", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class RestrictedTimeout(_coconut_union_RestrictedAction, _coconut.NamedTuple("RestrictedTimeout", [("delay", 'AnyDelay')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('delay',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        delay: AnyDelay  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay',))  #53 (line in Coconut source)
class RestrictedHibernate(_coconut_union_RestrictedAction, _coconut.NamedTuple("RestrictedHibernate", [("interval", 'TimeInterval')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('interval',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        interval: TimeInterval  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interval,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interval',))  #54 (line in Coconut source)
class RestrictedStop(_coconut_union_RestrictedAction, _coconut.NamedTuple("RestrictedStop", [("reason", 'ExitReason')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('reason',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        reason: ExitReason  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #55 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    RestrictedAction: _coconut.typing.TypeAlias = RestrictedContinue | RestrictedTimeout | RestrictedHibernate | RestrictedStop  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_RestrictedAction.__union_variants__ = (RestrictedContinue, RestrictedTimeout, RestrictedHibernate, RestrictedStop)  #48 (line in Coconut source)
    _coconut_union_RestrictedAction.__union__ = _coconut_union_RestrictedAction  #48 (line in Coconut source)
    RestrictedAction = _coconut_union_RestrictedAction  #48 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #58 (line in Coconut source)

def _changing(func: _coconut.typing.Callable[[_coconut_typevar_S_1], (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_S_1])]) -> RestrictedProcess[_coconut_typevar_S_1, _coconut_typevar_A_2]:  #58 (line in Coconut source)
    return RestrictedProcess(StateT(_coconut_base_compose(func, (Process.__pure__, 0, False))))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #58 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def _give(x: _coconut_typevar_A_3) -> RestrictedProcess[T.Any, _coconut_typevar_A_3]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(RestrictedProcess.__pure__)(x)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give)  #62 (line in Coconut source)


def say(text: str) -> RestrictedProcess[T.Any, Unit]:  #65 (line in Coconut source)
    """
    say :: String -> RestrictedProcess s ()
    """  #68 (line in Coconut source)
    return RestrictedProcess(StateT(lambda s: _say(text).__fmap__(const(((), s)))))  #69 (line in Coconut source)


#: getState :: RestrictedProcess s s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(say)  #65 (line in Coconut source)


getState: RestrictedProcess[T.Any, T.Any] = _changing(lambda s: (s, s))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def putState(state: _coconut_typevar_S_2) -> RestrictedProcess[_coconut_typevar_S_2, Unit]:  #76 (line in Coconut source)
    """
    putState :: s -> RestrictedProcess s ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda _: ((), state))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putState)  #76 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def modifyState(func: _coconut.typing.Callable[[_coconut_typevar_S_3], _coconut_typevar_S_3]) -> RestrictedProcess[_coconut_typevar_S_3, Unit]:  #83 (line in Coconut source)
    """
    modifyState :: (s -> s) -> RestrictedProcess s ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda s: ((), func(s)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyState)  #83 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def reply(x: _coconut_typevar_A_4) -> RestrictedProcess[T.Any, Result[_coconut_typevar_A_4]]:  #90 (line in Coconut source)
    """
    reply :: Serializable r => r -> RestrictedProcess s (Result r)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_give)(Reply(x))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reply)  #90 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def noReply(result: Result[_coconut_typevar_A_5]) -> RestrictedProcess[T.Any, Result[_coconut_typevar_A_5]]:  #97 (line in Coconut source)
    """
    noReply :: Serializable r => Result r -> RestrictedProcess s (Result r)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_give)(result)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noReply)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def haltNoReply(reason: ExitReason) -> RestrictedProcess[T.Any, Result[T.Any]]:  #104 (line in Coconut source)
    """
    haltNoReply :: Serializable r => ExitReason -> RestrictedProcess s (Result r)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(_give)(Stop(reason))  #108 (line in Coconut source)


#: continue :: RestrictedProcess s RestrictedAction
if not TYPE_CHECKING: _coconut_lazy_annotate_def(haltNoReply)  #104 (line in Coconut source)


continue_: RestrictedProcess[T.Any, RestrictedAction] = _give(RestrictedContinue())  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def timeoutAfter(delay: AnyDelay) -> RestrictedProcess[T.Any, RestrictedAction]:  #115 (line in Coconut source)
    """
    timeoutAfter :: Delay -> RestrictedProcess s RestrictedAction
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(_give)(RestrictedTimeout(delay))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeoutAfter)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def hibernate(interval: TimeInterval) -> RestrictedProcess[T.Any, RestrictedAction]:  #122 (line in Coconut source)
    """
    hibernate :: TimeInterval -> RestrictedProcess s RestrictedAction
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(_give)(RestrictedHibernate(interval))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hibernate)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def stop(reason: ExitReason) -> RestrictedProcess[T.Any, RestrictedAction]:  #129 (line in Coconut source)
    """
    stop :: ExitReason -> RestrictedProcess s RestrictedAction
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_give)(RestrictedStop(reason))  #133 (line in Coconut source)


# Handlers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _run(  #139 (line in Coconut source)
    proc: RestrictedProcess[T.Any, T.Any],  #140 (line in Coconut source)
    state: T.Any  #141 (line in Coconut source)
    ) -> Process[(_coconut.typing.Tuple[T.Any, T.Any])]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(Process.resolve)(runStateT(RestrictedProcess.resolve(proc).unRestricted, state))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #139 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _action(action: RestrictedAction, state: T.Any) -> ProcessAction[T.Any]:  #146 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #146 (line in Coconut source)
            if _coconut.isinstance(action, RestrictedContinue) or _coconut.isinstance(action, RestrictedTimeout) or _coconut.isinstance(action, RestrictedHibernate) or _coconut.isinstance(action, RestrictedStop):  #146 (line in Coconut source)
                pass  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                _coconut.match_must_be_total(action)  #146 (line in Coconut source)
        if _coconut.isinstance(action, RestrictedContinue):  #148 (line in Coconut source)
            return ProcessContinue(state)  #148 (line in Coconut source)
        if _coconut.isinstance(action, RestrictedTimeout):  #149 (line in Coconut source)
            delay = action.delay  #149 (line in Coconut source)
            return ProcessTimeout(delay, state)  #149 (line in Coconut source)
        if _coconut.isinstance(action, RestrictedHibernate):  #150 (line in Coconut source)
            interval = action.interval  #150 (line in Coconut source)
            return ProcessHibernate(interval, state)  #150 (line in Coconut source)
        if _coconut.isinstance(action, RestrictedStop):  #151 (line in Coconut source)
            reason = action.reason  #151 (line in Coconut source)
            return ProcessStop(reason)  #151 (line in Coconut source)


        raise _coconut.NotImplementedError  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('1 action, state', {"action": 'RestrictedAction', "state": 'T.Any', "return": 'ProcessAction[T.Any]'})  #146 (line in Coconut source)
    def _action(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, RestrictedContinue):  #148 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is RestrictedContinue and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, RestrictedContinue, 'RestrictedContinue', 0)  #148 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_1  #148 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                state = _coconut_match_set_name_state  #148 (line in Coconut source)

                return _coconut_tail_call_of(ProcessContinue)(state)  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, RestrictedTimeout):  #149 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is RestrictedTimeout and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, RestrictedTimeout, 'RestrictedTimeout', 1)  #149 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_4  #149 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_5[0]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #149 (line in Coconut source)
                state = _coconut_match_set_name_state  #149 (line in Coconut source)

                return _coconut_tail_call_of(ProcessTimeout)(delay, state)  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RestrictedHibernate):  #150 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is RestrictedHibernate and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, RestrictedHibernate, 'RestrictedHibernate', 1)  #150 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_7  #150 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_interval = _coconut_match_temp_8[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                interval = _coconut_match_set_name_interval  #150 (line in Coconut source)
                state = _coconut_match_set_name_state  #150 (line in Coconut source)

                return _coconut_tail_call_of(ProcessHibernate)(interval, state)  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2:  #151 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, RestrictedStop):  #151 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is RestrictedStop and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, RestrictedStop, 'RestrictedStop', 1)  #151 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_10[0]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #151 (line in Coconut source)

                return _coconut_tail_call_of(ProcessStop)(reason)  #151 (line in Coconut source)



        if _coconut_match_check_0 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _action', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def _reply(result: Result[T.Any], state: T.Any) -> ProcessReply[T.Any, T.Any]:  #154 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #154 (line in Coconut source)
            if _coconut.isinstance(result, Reply) or _coconut.isinstance(result, Timeout) or _coconut.isinstance(result, Hibernate) or _coconut.isinstance(result, Stop):  #154 (line in Coconut source)
                pass  #154 (line in Coconut source)
            else:  #154 (line in Coconut source)
                _coconut.match_must_be_total(result)  #154 (line in Coconut source)
        if _coconut.isinstance(result, Reply):  #156 (line in Coconut source)
            _coconut_case_x_0 = result.result  #156 (line in Coconut source)
            return ReplyWith(_coconut_case_x_0, ProcessContinue(state))  #156 (line in Coconut source)
        if _coconut.isinstance(result, Timeout):  #157 (line in Coconut source)
            delay = result.delay  #157 (line in Coconut source)
            _coconut_case_x_1 = result.result  #157 (line in Coconut source)
            return ReplyWith(_coconut_case_x_1, ProcessTimeout(delay, state))  #157 (line in Coconut source)
        if _coconut.isinstance(result, Hibernate):  #158 (line in Coconut source)
            interval = result.interval  #158 (line in Coconut source)
            _coconut_case_x_2 = result.result  #158 (line in Coconut source)
            return ReplyWith(_coconut_case_x_2, ProcessHibernate(interval, state))  #158 (line in Coconut source)
        if _coconut.isinstance(result, Stop):  #159 (line in Coconut source)
            reason = result.reason  #159 (line in Coconut source)
            return NoReply(ProcessStop(reason))  #159 (line in Coconut source)


        raise _coconut.NotImplementedError  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('1 result, state', {"result": 'Result[T.Any]', "state": 'T.Any', "return": 'ProcessReply[T.Any, T.Any]'})  #154 (line in Coconut source)
    def _reply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #156 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Reply):  #156 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Reply and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Reply, 'Reply', 1)  #156 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_12  #156 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                x = _coconut_match_set_name_x  #156 (line in Coconut source)
                state = _coconut_match_set_name_state  #156 (line in Coconut source)

                return _coconut_tail_call_of(ReplyWith)(x, ProcessContinue(state))  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Timeout):  #157 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Timeout and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, Timeout, 'Timeout', 2)  #157 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_15  #157 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_16[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[1]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #157 (line in Coconut source)
                x = _coconut_match_set_name_x  #157 (line in Coconut source)
                state = _coconut_match_set_name_state  #157 (line in Coconut source)

                return _coconut_tail_call_of(ReplyWith)(x, ProcessTimeout(delay, state))  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #158 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Hibernate):  #158 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Hibernate and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Hibernate, 'Hibernate', 2)  #158 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_18  #158 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_interval = _coconut_match_temp_19[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[1]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                interval = _coconut_match_set_name_interval  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                state = _coconut_match_set_name_state  #158 (line in Coconut source)

                return _coconut_tail_call_of(ReplyWith)(x, ProcessHibernate(interval, state))  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Stop):  #159 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Stop and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Stop, 'Stop', 1)  #159 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_21[0]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #159 (line in Coconut source)

                return _coconut_tail_call_of(NoReply)(ProcessStop(reason))  #159 (line in Coconut source)



        if _coconut_match_check_1 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reply', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




@_coconut_tco  #162 (line in Coconut source)
def _acting(handler: T.Any, state: T.Any, x: T.Any) -> Process[ProcessAction[T.Any]]:  #162 (line in Coconut source)
    return _coconut_tail_call_of(_run(handler(x), state).__fmap__)(lambda found: _action(found[0], found[1]))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acting)  #162 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _replying(  #166 (line in Coconut source)
    handler: T.Any,  #167 (line in Coconut source)
    state: T.Any,  #168 (line in Coconut source)
    x: T.Any  #169 (line in Coconut source)
    ) -> Process[ProcessReply[T.Any, T.Any]]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_run(handler(x), state).__fmap__)(lambda found: _reply(found[0], found[1]))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replying)  #166 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def handleCall(  #174 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #175 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_6], RestrictedProcess[_coconut_typevar_S_4, Result[_coconut_typevar_B_0]]]  #176 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_4]:  #177 (line in Coconut source)
    """
    handleCall :: (Serializable a, Serializable b) => (a -> RestrictedProcess s (Result b)) -> Dispatcher s
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_Server.handleCall)(tp, _coconut_partial(_replying, handler))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCall)  #174 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def handleCallIf(  #184 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #185 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_5, _coconut_typevar_A_7],  #186 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_7], RestrictedProcess[_coconut_typevar_S_5, Result[_coconut_typevar_B_1]]]  #187 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_5]:  #188 (line in Coconut source)
    """
    handleCallIf :: (Serializable a, Serializable b) => Condition s a -> (a -> RestrictedProcess s (Result b)) -> Dispatcher s
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_Server.handleCallIf)(tp, cond, _coconut_partial(_replying, handler))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallIf)  #184 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #195 (line in Coconut source)
_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def handleCast(  #195 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_8],  #196 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_8], RestrictedProcess[_coconut_typevar_S_6, RestrictedAction]]  #197 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_6]:  #198 (line in Coconut source)
    """
    handleCast :: Serializable a => (a -> RestrictedProcess s RestrictedAction) -> Dispatcher s
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_Server.handleCast)(tp, _coconut_partial(_acting, handler))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCast)  #195 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def handleCastIf(  #205 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #206 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_7, _coconut_typevar_A_9],  #207 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_9], RestrictedProcess[_coconut_typevar_S_7, RestrictedAction]]  #208 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_7]:  #209 (line in Coconut source)
    """
    handleCastIf :: Serializable a => Condition s a -> (a -> RestrictedProcess s RestrictedAction) -> Dispatcher s
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_Server.handleCastIf)(tp, cond, _coconut_partial(_acting, handler))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCastIf)  #205 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def handleInfo(  #216 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10],  #217 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_10], RestrictedProcess[_coconut_typevar_S_8, RestrictedAction]]  #218 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_8]:  #219 (line in Coconut source)
    """
    handleInfo :: Serializable a => (a -> RestrictedProcess s RestrictedAction) -> DeferredDispatcher s
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_Server.handleInfo)(tp, _coconut_partial(_acting, handler))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleInfo)  #216 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def handleExit(  #226 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11],  #227 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_11], RestrictedProcess[_coconut_typevar_S_9, RestrictedAction]]  #228 (line in Coconut source)
    ) -> ExitSignalDispatcher[_coconut_typevar_S_9]:  #229 (line in Coconut source)
    """
    handleExit :: Serializable a => (a -> RestrictedProcess s RestrictedAction) -> ExitSignalDispatcher s
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_Server.handleExit)(tp, lambda _, state, x: _acting(handler, state, x))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleExit)  #226 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #236 (line in Coconut source)

def handleTimeout(  #236 (line in Coconut source)
    handler: _coconut.typing.Callable[[AnyDelay], RestrictedProcess[_coconut_typevar_S_10, RestrictedAction]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_10,  #237 (line in Coconut source)
    AnyDelay], Process[ProcessAction[_coconut_typevar_S_10]]]):  #238 (line in Coconut source)
    """
    handleTimeout :: (Delay -> RestrictedProcess s RestrictedAction) -> TimeoutHandler s
    """  #241 (line in Coconut source)
    return _coconut_partial(_acting, handler)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleTimeout)  #236 (line in Coconut source)


__all__ = [  #245 (line in Coconut source)
    "RestrictedProcess",  #246 (line in Coconut source)
    "Result",  #247 (line in Coconut source)
    "Reply",  #248 (line in Coconut source)
    "Timeout",  #249 (line in Coconut source)
    "Hibernate",  #250 (line in Coconut source)
    "Stop",  #251 (line in Coconut source)
    "RestrictedAction",  #252 (line in Coconut source)
    "RestrictedContinue",  #253 (line in Coconut source)
    "RestrictedTimeout",  #254 (line in Coconut source)
    "RestrictedHibernate",  #255 (line in Coconut source)
    "RestrictedStop",  #256 (line in Coconut source)
    "say",  #257 (line in Coconut source)
    "getState",  #258 (line in Coconut source)
    "putState",  #259 (line in Coconut source)
    "modifyState",  #260 (line in Coconut source)
    "reply",  #261 (line in Coconut source)
    "noReply",  #262 (line in Coconut source)
    "haltNoReply",  #263 (line in Coconut source)
    "continue_",  #264 (line in Coconut source)
    "timeoutAfter",  #265 (line in Coconut source)
    "hibernate",  #266 (line in Coconut source)
    "stop",  #267 (line in Coconut source)
    "handleCall",  #268 (line in Coconut source)
    "handleCallIf",  #269 (line in Coconut source)
    "handleCast",  #270 (line in Coconut source)
    "handleCastIf",  #271 (line in Coconut source)
    "handleInfo",  #272 (line in Coconut source)
    "handleExit",  #273 (line in Coconut source)
    "handleTimeout"]  #274 (line in Coconut source)
