#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7fc1779e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Pipes/Concurrent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Concurrent (the pipes-concurrency package): pipelines in several threads,
which hand each other values through mailboxes.

    withBuffer(
        bounded(10),
        output => runEffect(lines >-> toOutput(output)),
        input => runEffect(fromInput(input) >-> P.stdoutLn),
    )

An Output is what values are sent to, and an Input where they're received from.
Both can be joined with <>. Each tells when there's no use in going on: send gives
False, and recv Nothing, once a mailbox is sealed, which also happens by itself
when nothing has its Output any more, or nothing its Input.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import alt  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import seqM  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #23 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #24 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import TBQueue  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import check  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTBQueueIO  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTQueueIO  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTBQueue  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTQueue  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import takeTMVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryReadTBQueue  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import tryTakeTMVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTBQueue  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTQueue  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import mkWeakTVar  #46 (line in Coconut source)
from prelude.Control.Exception import bracket  #47 (line in Coconut source)
from prelude.Control.Exception import finally_  #47 (line in Coconut source)
from prelude.Data.Void import absurd  #48 (line in Coconut source)
from prelude.Pipes import Consumer  #49 (line in Coconut source)
from prelude.Pipes import Producer  #49 (line in Coconut source)
from prelude.Pipes import await_  #49 (line in Coconut source)
from prelude.Pipes import yield_  #49 (line in Coconut source)
from prelude.Pipes import _Return  #49 (line in Coconut source)
from prelude.System.Mem import performGC  #50 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_Input(_coconut.typing.Tuple['STM[Maybe[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __match_args__ = ('recv',)  #53 (line in Coconut source)
        def __new__(cls, recv: 'STM[Maybe[_coconut_typevar_A_0]]'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def recv(self) -> 'STM[Maybe[_coconut_typevar_A_0]]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields_Input(_coconut.NamedTuple("Input", [("recv", 'STM[Maybe[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class Input(_coconut_data_fields_Input[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #53 (line in Coconut source)
    """
    newtype Input a = Input {recv :: STM (Maybe a)}
    -- a Functor, Applicative, Monad, Alternative, and Monoid. recv is Nothing
    --  once there's nothing left
    """  #58 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('recv',)  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        recv: STM[Maybe[_coconut_typevar_A_0]]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (recv,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #53 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #53 (line in Coconut source)
        __iter_getitem__ = None  #53 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Input[_coconut_typevar_B_0]:  #60 (line in Coconut source)
        return Input(STM.__pure__(Just(x)))  #60 (line in Coconut source)


    def __fmap__(  #62 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Input[_coconut_typevar_B_1]:  #63 (line in Coconut source)
        return Input(  #62 (line in Coconut source)
            self.recv.__fmap__(_coconut.operator.methodcaller("__fmap__", func)))  #63 (line in Coconut source)


    def __bind__(self,  #66 (line in Coconut source)
            func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #68 (line in Coconut source)
        Input[_coconut_typevar_B_2]]) -> Input[_coconut_typevar_B_2]:  #66 (line in Coconut source)
        return Input(  #66 (line in Coconut source)
            self.recv.__bind__(_coconut_lambda_partial(maybe,  #67 (line in Coconut source)
                STM.__pure__(nothing), lambda x: ((asTypeOf)(func(x), _no_input)).recv)))  #68 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __empty__() -> Input[T.Any]:  #73 (line in Coconut source)
        return Input(STM.__pure__(nothing))  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __mempty__() -> Input[T.Any]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(Input.__empty__)()  #76 (line in Coconut source)


    def __alt__(  #78 (line in Coconut source)
            self, other:  #80 (line in Coconut source)
        Input[_coconut_typevar_B_3]) -> Input[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(rest if found == nothing else pure(found)) for [rest, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #81 (line in Coconut source)
        else:  #78 (line in Coconut source)
            @_coconut_tco  #78 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #78 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut.unmatched  #78 (line in Coconut source)
                    rest = _coconut.unmatched  #81 (line in Coconut source)
                    found = _coconut.unmatched  #81 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #78 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #78 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((rest, found))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #78 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((rest, found))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #78 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_0[1]  #78 (line in Coconut source)
                if _coconut_match_kwargs:  #78 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((rest, found))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #78 (line in Coconut source)
                found = _coconut_match_set_name_found  #78 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #78 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((rest, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
                if found == nothing:  #81 (line in Coconut source)
                    return rest  #81 (line in Coconut source)
                return _coconut_tail_call_of(pure)(found)  #81 (line in Coconut source)

        return Input(  #78 (line in Coconut source)
            alt(  #79 (line in Coconut source)
                self.recv.__fmap__(_coconut_partial((_coconut_comma_op), other.recv)), other.recv.__fmap__(_coconut_partial((_coconut_comma_op), self.recv))  #80 (line in Coconut source)
            ).__bind__(((lambda _coconut_lambda_arg_0: ([(rest if found == nothing else pure(found)) for [rest, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #81 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mappend__(self, other: Input[_coconut_typevar_B_4]) -> Input[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #84 (line in Coconut source)


    def __repr__(self) -> str:  #86 (line in Coconut source)
        return "<Input>"  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('recv',))  #86 (line in Coconut source)

_no_input: Input[T.Any] = Input.__empty__()  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _either_one(one: STM[bool], other: STM[bool]) -> STM[bool]:  #92 (line in Coconut source)
    return _coconut_tail_call_of(one.__bind__)(lambda x: other.__fmap__(lambda y: x or y))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either_one)  #92 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_fields_Output(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_1], STM[bool]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #96 (line in Coconut source)
        __match_args__ = ('send',)  #96 (line in Coconut source)
        def __new__(cls, send: '_coconut.typing.Callable[[_coconut_typevar_A_1], STM[bool]]'):  #96 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def send(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], STM[bool]]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_Output(_coconut.NamedTuple("Output", [("send", '_coconut.typing.Callable[[_coconut_typevar_A_1], STM[bool]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class Output(_coconut_data_fields_Output[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #96 (line in Coconut source)
    """
    newtype Output a = Output {send :: a -> STM Bool}
    -- a Contravariant, Divisible, Decidable, and Monoid, which sends to both.
    --  send is False once nothing can receive it
    """  #101 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('send',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        send: _coconut.typing.Callable[[_coconut_typevar_A_1], STM[bool]]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (send,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)

    @staticmethod  #102 (line in Coconut source)
    def __mempty__() -> Output[T.Any]:  #103 (line in Coconut source)
        return Output(lambda _: STM.__pure__(False))  #103 (line in Coconut source)


    def __mappend__(self, other: Output[_coconut_typevar_A_1]) -> Output[_coconut_typevar_A_1]:  #105 (line in Coconut source)
        return Output(  #105 (line in Coconut source)
            lambda x: _either_one(self.send(x), other.send(x)))  #106 (line in Coconut source)


    def __contramap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_5], _coconut_typevar_A_1]) -> Output[_coconut_typevar_B_5]:  #109 (line in Coconut source)
        return Output(_coconut_base_compose(func, (self.send, 0, False)))  #109 (line in Coconut source)


    @staticmethod  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def __conquer__() -> Output[T.Any]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(Output.__mempty__)()  #112 (line in Coconut source)


    def __divide__(  #114 (line in Coconut source)
        self,  #115 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[_coconut_typevar_A_1, T.Any])],  #116 (line in Coconut source)
        other: Output[T.Any]  #117 (line in Coconut source)
        ) -> Output[T.Any]:  #118 (line in Coconut source)
        return Output(lambda x: _both_parts(self, other, func(x)))  #119 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    def __lose__(func: _coconut.typing.Callable[[T.Any], T.Never]) -> Output[T.Any]:  #122 (line in Coconut source)
        return Output(_coconut_base_compose(func, (absurd, 0, False)))  #122 (line in Coconut source)


    def __choose__(  #124 (line in Coconut source)
        self,  #125 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Either[_coconut_typevar_A_1, T.Any]],  #126 (line in Coconut source)
        other: Output[T.Any]  #127 (line in Coconut source)
        ) -> Output[T.Any]:  #128 (line in Coconut source)
        return Output(_coconut_base_compose(func, (_coconut_partial(either, self.send, other.send), 0, False)))  #128 (line in Coconut source)


    def __repr__(self) -> str:  #130 (line in Coconut source)
        return "<Output>"  #130 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('send',))  #130 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def _both_parts(  #133 (line in Coconut source)
    one: Output[T.Any],  #134 (line in Coconut source)
    other: Output[T.Any],  #135 (line in Coconut source)
    x: (_coconut.typing.Tuple[T.Any, T.Any])  #136 (line in Coconut source)
    ) -> STM[bool]:  #137 (line in Coconut source)
    return _coconut_tail_call_of(_either_one)(one.send(x[0]), other.send(x[1]))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both_parts)  #133 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #141 (line in Coconut source)
if TYPE_CHECKING:  #141 (line in Coconut source)
    Mailbox = _coconut.TypeAliasType("Mailbox", '(_coconut.typing.Tuple[Output[_coconut_typevar_A_2], Input[_coconut_typevar_A_2]])', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    Mailbox = _coconut_type_alias('Mailbox', '(_coconut.typing.Tuple[Output[_coconut_typevar_A_2], Input[_coconut_typevar_A_2]])', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #141 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def fromMailbox(box: Mailbox[_coconut_typevar_A_3]) -> Producer[_coconut_typevar_A_3, Unit]:  #144 (line in Coconut source)
    """
    fromMailbox :: (MonadIO m) => Mailbox a -> Producer' a m ()
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(fromInput)(box[1])  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMailbox)  #144 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def toMailbox(box: Mailbox[_coconut_typevar_A_4]) -> Consumer[_coconut_typevar_A_4, Unit]:  #151 (line in Coconut source)
    """
    toMailbox :: (MonadIO m) => Mailbox a -> Consumer' a m ()
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(toOutput)(box[0])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMailbox)  #151 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def send_(box: Mailbox[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> STM[bool]:  #158 (line in Coconut source)
    """
    send' :: Mailbox a -> a -> STM Bool
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(box[0].send)(x)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send_)  #158 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #165 (line in Coconut source)

def recv_(box: Mailbox[_coconut_typevar_A_6]) -> STM[Maybe[_coconut_typevar_A_6]]:  #165 (line in Coconut source)
    """
    recv' :: Mailbox a -> STM (Maybe a)
    """  #168 (line in Coconut source)
    return box[1].recv  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recv_)  #165 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #173 (line in Coconut source)

@do  #172 (line in Coconut source)
@_coconut_lazy_annotated  #173 (line in Coconut source)
async def toOutput(output: Output[_coconut_typevar_A_7]) -> Consumer[_coconut_typevar_A_7, Unit]:  #173 (line in Coconut source)
    """
    toOutput :: (MonadIO m) => Output a -> Consumer' a m ()
    -- sends everything, for as long as something can receive it
    """  #177 (line in Coconut source)
    x = await await_  #178 (line in Coconut source)
    alive = await liftIO(atomically(output.send(x)))  #179 (line in Coconut source)
    return toOutput(output) if alive else _Return(())  #180 (line in Coconut source)



_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #184 (line in Coconut source)

@do  #183 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
async def fromInput(source: Input[_coconut_typevar_A_8]) -> Producer[_coconut_typevar_A_8, Unit]:  #184 (line in Coconut source)
    """
    fromInput :: (MonadIO m) => Input a -> Producer' a m ()
    """  #187 (line in Coconut source)
    _coconut_case_match_to_0 = await liftIO(atomically(source.recv))  #188 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #189 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #189 (line in Coconut source)
        x = _coconut.unmatched  #189 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #189 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #189 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #189 (line in Coconut source)
            _coconut_case_match_check_0 = True  #189 (line in Coconut source)
    if _coconut_case_match_check_0:  #189 (line in Coconut source)
        x = _coconut_match_set_name_x  #189 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #189 (line in Coconut source)
        await yield_(x)  #190 (line in Coconut source)
        return fromInput(source)  #191 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
        return _Return(())  #193 (line in Coconut source)


# Buffers:



_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #199 (line in Coconut source)
class _coconut_union_Buffer(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_9]):  #199 (line in Coconut source)
    """
    data Buffer a = Unbounded | Bounded Int | Single | Latest a | Newest Int | New
    -- what a mailbox keeps of what hasn't been received yet
    """  #203 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Buffer[_coconut.typing.Any]], ...]]'  #199 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Buffer[_coconut.typing.Any]]]'  #199 (line in Coconut source)
    else:  #199 (line in Coconut source)
        _coconut_union_variants = ('Unbounded', 'Bounded', 'Single', 'Latest', 'Newest', 'New')  #199 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Buffer = _coconut.class_named(_coconut_py_str('Buffer'))(_coconut_union_Buffer)  #199 (line in Coconut source)
class Unbounded(_coconut_union_Buffer[_coconut_typevar_A_9], _coconut.collections.namedtuple("Unbounded", ()), _coconut.union_variant):  #204 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)

if TYPE_CHECKING:  #205 (line in Coconut source)
    class _coconut_data_fields_Bounded(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #205 (line in Coconut source)
        __match_args__ = ('size',)  #205 (line in Coconut source)
        def __new__(cls, size: 'int') -> 'Bounded[_coconut.typing.Any]':  #205 (line in Coconut source)
            raise _coconut.NotImplementedError()  #205 (line in Coconut source)
        @_coconut.property  #205 (line in Coconut source)
        def size(self) -> 'int':  #205 (line in Coconut source)
            raise _coconut.NotImplementedError()  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    class _coconut_data_fields_Bounded(_coconut.NamedTuple("Bounded", [("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #205 (line in Coconut source)
        __slots__ = ()  #205 (line in Coconut source)
class Bounded(_coconut_union_Buffer[_coconut_typevar_A_9], _coconut_data_fields_Bounded[_coconut_typevar_A_9], _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('size',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        size: int  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #205 (line in Coconut source)
class Single(_coconut_union_Buffer[_coconut_typevar_A_9], _coconut.collections.namedtuple("Single", ()), _coconut.union_variant):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ()  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)

if TYPE_CHECKING:  #207 (line in Coconut source)
    class _coconut_data_fields_Latest(_coconut.typing.Tuple['_coconut_typevar_A_9'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #207 (line in Coconut source)
        __match_args__ = ('x',)  #207 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_9'):  #207 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #207 (line in Coconut source)
        @_coconut.property  #207 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_9':  #207 (line in Coconut source)
            raise _coconut.NotImplementedError()  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    class _coconut_data_fields_Latest(_coconut.NamedTuple("Latest", [("x", '_coconut_typevar_A_9')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #207 (line in Coconut source)
        __slots__ = ()  #207 (line in Coconut source)
class Latest(_coconut_union_Buffer[_coconut_typevar_A_9], _coconut_data_fields_Latest[_coconut_typevar_A_9], _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('x',)  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        x: _coconut_typevar_A_9  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #207 (line in Coconut source)
if TYPE_CHECKING:  #208 (line in Coconut source)
    class _coconut_data_fields_Newest(_coconut.typing.Tuple['int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #208 (line in Coconut source)
        __match_args__ = ('size',)  #208 (line in Coconut source)
        def __new__(cls, size: 'int') -> 'Newest[_coconut.typing.Any]':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
        @_coconut.property  #208 (line in Coconut source)
        def size(self) -> 'int':  #208 (line in Coconut source)
            raise _coconut.NotImplementedError()  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    class _coconut_data_fields_Newest(_coconut.NamedTuple("Newest", [("size", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #208 (line in Coconut source)
        __slots__ = ()  #208 (line in Coconut source)
class Newest(_coconut_union_Buffer[_coconut_typevar_A_9], _coconut_data_fields_Newest[_coconut_typevar_A_9], _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('size',)  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        size: int  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #208 (line in Coconut source)
class New(_coconut_union_Buffer[_coconut_typevar_A_9], _coconut.collections.namedtuple("New", ()), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ()  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)



#: unbounded :: Buffer a
#: -- everything
if TYPE_CHECKING:  #199 (line in Coconut source)
    Buffer: _coconut.typing.TypeAlias = _coconut.typing.Union[Unbounded[_coconut_typevar_A_9], Bounded[_coconut_typevar_A_9], Single[_coconut_typevar_A_9], Latest[_coconut_typevar_A_9], Newest[_coconut_typevar_A_9], New[_coconut_typevar_A_9]]  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    _coconut_union_Buffer.__union_variants__ = (Unbounded, Bounded, Single, Latest, Newest, New)  #199 (line in Coconut source)
    _coconut_union_Buffer.__union__ = _coconut_union_Buffer  #199 (line in Coconut source)
    Buffer = _coconut_union_Buffer  #199 (line in Coconut source)

unbounded: Buffer[T.Any] = Unbounded()  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


def bounded(size: int) -> Buffer[T.Any]:  #217 (line in Coconut source)
    """
    bounded :: Int -> Buffer a
    -- so many values, where sending another one waits until there's room
    """  #221 (line in Coconut source)
    return Single() if size == 1 else Bounded(size)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounded)  #217 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #225 (line in Coconut source)

def latest(x: _coconut_typevar_A_10) -> Buffer[_coconut_typevar_A_10]:  #225 (line in Coconut source)
    """
    latest :: a -> Buffer a
    -- the last value, which can be received any number of times, or x if there
    --  isn't one yet. Sending never waits
    """  #230 (line in Coconut source)
    return Latest(x)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(latest)  #225 (line in Coconut source)


def newest(size: int) -> Buffer[T.Any]:  #234 (line in Coconut source)
    """
    newest :: Int -> Buffer a
    -- the last so many values. Sending never waits
    """  #238 (line in Coconut source)
    return New() if size == 1 else Newest(size)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newest)  #234 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _queue(buffer: Buffer[T.Any]) -> IO[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], STM[Unit]], STM[T.Any]])]:  #242 (line in Coconut source)
        """How to write to a new mailbox with this buffer, and read from it."""  #242 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #242 (line in Coconut source)
            if _coconut.isinstance(buffer, Unbounded) or _coconut.isinstance(buffer, Bounded) or _coconut.isinstance(buffer, Single) or _coconut.isinstance(buffer, Latest) or _coconut.isinstance(buffer, Newest) or _coconut.isinstance(buffer, New):  #242 (line in Coconut source)
                pass  #242 (line in Coconut source)
            else:  #242 (line in Coconut source)
                _coconut.match_must_be_total(buffer)  #242 (line in Coconut source)
        if _coconut.isinstance(buffer, Unbounded):  #245 (line in Coconut source)
            return newTQueueIO.__fmap__(lambda q: (_coconut_partial(writeTQueue, q), readTQueue(q)))  #245 (line in Coconut source)
        if _coconut.isinstance(buffer, Bounded):  #246 (line in Coconut source)
            _coconut_case_size_0 = buffer.size  #246 (line in Coconut source)
            return newTBQueueIO(_coconut_case_size_0).__fmap__(  #246 (line in Coconut source)
                lambda q: (_coconut_partial(writeTBQueue, q), readTBQueue(q)))  #247 (line in Coconut source)
        if _coconut.isinstance(buffer, Single):  #249 (line in Coconut source)
            return newEmptyTMVarIO.__fmap__(lambda m: (_coconut_partial(putTMVar, m), takeTMVar(m)))  #249 (line in Coconut source)
        if _coconut.isinstance(buffer, Latest):  #250 (line in Coconut source)
            _coconut_case_x_0 = buffer.x  #250 (line in Coconut source)
            return newTVarIO(_coconut_case_x_0).__fmap__(lambda t: (_coconut_partial(writeTVar, t), readTVar(t)))  #250 (line in Coconut source)
        if _coconut.isinstance(buffer, Newest):  #251 (line in Coconut source)
            _coconut_case_size_1 = buffer.size  #251 (line in Coconut source)
            return newTBQueueIO(_coconut_case_size_1).__fmap__(  #251 (line in Coconut source)
                lambda q: (_coconut_partial(_write_newest, q), readTBQueue(q)))  #252 (line in Coconut source)
        if _coconut.isinstance(buffer, New):  #254 (line in Coconut source)
            return newEmptyTMVarIO.__fmap__(  #254 (line in Coconut source)
                lambda m: ((lambda x: (seqM)(tryTakeTMVar(m), putTMVar(m, x))), takeTMVar(m)))  #255 (line in Coconut source)


        raise _coconut.NotImplementedError  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('1 buffer', {"buffer": 'Buffer[T.Any]', "return": 'IO[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], STM[Unit]], STM[T.Any]])]'})  #242 (line in Coconut source)
    def _queue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """How to write to a new mailbox with this buffer, and read from it."""  #242 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        if not _coconut_match_check_0:  #245 (line in Coconut source)
            if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Unbounded):  #245 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Unbounded and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Unbounded, 'Unbounded', 0)  #245 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_0 = True  #245 (line in Coconut source)
            if _coconut_match_check_0:  #245 (line in Coconut source)

                return _coconut_tail_call_of(newTQueueIO.__fmap__)(lambda q: (_coconut_partial(writeTQueue, q), readTQueue(q)))  #245 (line in Coconut source)

        if not _coconut_match_check_0:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Bounded):  #246 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Bounded and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Bounded, 'Bounded', 1)  #246 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_5[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_0 = True  #246 (line in Coconut source)
            if _coconut_match_check_0:  #246 (line in Coconut source)
                size = _coconut_match_set_name_size  #246 (line in Coconut source)

                return _coconut_tail_call_of(newTBQueueIO(size).__fmap__)(  #246 (line in Coconut source)
                    lambda q: (_coconut_partial(writeTBQueue, q), readTBQueue(q)))  #247 (line in Coconut source)

        if not _coconut_match_check_0:  #249 (line in Coconut source)
            if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Single):  #249 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Single and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Single, 'Single', 0)  #249 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)

                return _coconut_tail_call_of(newEmptyTMVarIO.__fmap__)(lambda m: (_coconut_partial(putTMVar, m), takeTMVar(m)))  #249 (line in Coconut source)

        if not _coconut_match_check_0:  #250 (line in Coconut source)
            if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Latest):  #250 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Latest and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Latest, 'Latest', 1)  #250 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #250 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_0 = True  #250 (line in Coconut source)
            if _coconut_match_check_0:  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)

                return _coconut_tail_call_of(newTVarIO(x).__fmap__)(lambda t: (_coconut_partial(writeTVar, t), readTVar(t)))  #250 (line in Coconut source)

        if not _coconut_match_check_0:  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Newest):  #251 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Newest and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Newest, 'Newest', 1)  #251 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_11[0]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                size = _coconut_match_set_name_size  #251 (line in Coconut source)

                return _coconut_tail_call_of(newTBQueueIO(size).__fmap__)(  #251 (line in Coconut source)
                    lambda q: (_coconut_partial(_write_newest, q), readTBQueue(q)))  #252 (line in Coconut source)

        if not _coconut_match_check_0:  #254 (line in Coconut source)
            if _coconut_match_args_len == 1:  #254 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, New):  #254 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is New and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, New, 'New', 0)  #254 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_0 = True  #254 (line in Coconut source)
            if _coconut_match_check_0:  #254 (line in Coconut source)

                return _coconut_tail_call_of(newEmptyTMVarIO.__fmap__)(  #254 (line in Coconut source)
                    lambda m: ((lambda x: (seqM)(tryTakeTMVar(m), putTMVar(m, x))), takeTMVar(m)))  #255 (line in Coconut source)



        if _coconut_match_check_0 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _queue', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




@_coconut_tco  #259 (line in Coconut source)
def _write_newest(q: TBQueue[T.Any], x: T.Any) -> STM[Unit]:  #259 (line in Coconut source)
    return _coconut_tail_call_of(alt)(  #259 (line in Coconut source)
        writeTBQueue(q, x), tryReadTBQueue(q).__bind__(lambda _: _write_newest(q, x)))  #260 (line in Coconut source)


# Mailboxes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_newest)  #259 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def spawn(buffer: Buffer[_coconut_typevar_A_11]) -> IO[Mailbox[_coconut_typevar_A_11]]:  #267 (line in Coconut source)
    """
    spawn :: Buffer a -> IO (Output a, Input a)
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(spawn_(buffer).__fmap__)(_coconut.operator.itemgetter((_coconut.slice(None, 2))))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #267 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def spawn_(buffer: Buffer[_coconut_typevar_A_12]) -> IO[(_coconut.typing.Tuple[Output[_coconut_typevar_A_12], Input[_coconut_typevar_A_12], STM[Unit]])]:  #274 (line in Coconut source)
    """
    spawn' :: Buffer a -> IO (Output a, Input a, STM ())
    -- also gives an action that seals the mailbox: what's in it can still be
    --  received, and nothing can be sent any more
    """  #279 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #280 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_match_set_name_write = _coconut.unmatched  #280 (line in Coconut source)
            _coconut_match_set_name_read = _coconut.unmatched  #280 (line in Coconut source)
            write = _coconut.unmatched  #280 (line in Coconut source)
            read = _coconut.unmatched  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((write, read))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_args[0]  #280 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((write, read))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
        _coconut_match_set_name_write = _coconut_match_temp_14[0]  #280 (line in Coconut source)
        _coconut_match_set_name_read = _coconut_match_temp_14[1]  #280 (line in Coconut source)
        if _coconut_match_kwargs:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((write, read))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
        write = _coconut_match_set_name_write  #280 (line in Coconut source)
        read = _coconut_match_set_name_read  #280 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #280 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((write, read))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                sealed = _coconut.typing.cast(_coconut.typing.Any, None)  #280 (line in Coconut source)
            else:  #280 (line in Coconut source)
                try: sealed = _coconut_lambda_locals_0['sealed'] if 'sealed' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #280 (line in Coconut source)
                except _coconut.NameError: pass  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_lambda_2 = (  #282 (line in Coconut source)
                    lambda _coconut_lambda_arg_0: ([((  #281 (line in Coconut source)
                        Output(lambda x: _unless(sealed, write(x)).__bind__(  #282 (line in Coconut source)
                            lambda sent: readTVar(sending).__fmap__(const(sent)))),  #283 (line in Coconut source)
                        Input(alt(  #285 (line in Coconut source)
                            read.__fmap__(Just),  #286 (line in Coconut source)
                            readTVar(sealed).__bind__(check).__fmap__(const(nothing))  #287 (line in Coconut source)
                        ).__bind__(lambda found: readTVar(receiving).__fmap__(const(found)))),  #288 (line in Coconut source)
                        writeTVar(sealed, True))) for  #289 (line in Coconut source)
                    [sending, receiving] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #281 (line in Coconut source)
            else:  #280 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #280 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
                    if TYPE_CHECKING:  #280 (line in Coconut source)
                        _coconut_match_set_name_sending = _coconut.unmatched  #280 (line in Coconut source)
                        _coconut_match_set_name_receiving = _coconut.unmatched  #280 (line in Coconut source)
                        sending = _coconut.unmatched  #280 (line in Coconut source)
                        receiving = _coconut.unmatched  #280 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #280 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sending, receiving))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #280 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #280 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sending, receiving))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
                    _coconut_match_set_name_sending = _coconut_match_temp_15[0]  #280 (line in Coconut source)
                    _coconut_match_set_name_receiving = _coconut_match_temp_15[1]  #280 (line in Coconut source)
                    if _coconut_match_kwargs:  #280 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((sending, receiving))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
                    sending = _coconut_match_set_name_sending  #280 (line in Coconut source)
                    receiving = _coconut_match_set_name_receiving  #280 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #280 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((sending, receiving))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)
                    return (Output(lambda x: _unless(sealed, write(x)).__bind__(  #282 (line in Coconut source)
                                lambda sent: readTVar(sending).__fmap__(const(sent)))),  #283 (line in Coconut source)
                            Input(alt(  #285 (line in Coconut source)
                                read.__fmap__(Just),  #286 (line in Coconut source)
                                readTVar(sealed).__bind__(check).__fmap__(const(nothing))  #287 (line in Coconut source)
                            ).__bind__(lambda found: readTVar(receiving).__fmap__(const(found)))),  #288 (line in Coconut source)
                            writeTVar(sealed, True))  #289 (line in Coconut source)

            return _coconut_lambda_2  #280 (line in Coconut source)
        return _coconut_tail_call_of(newTVarIO(False).__bind__)(  #280 (line in Coconut source)
            lambda sealed: _ends(writeTVar(sealed, True)).__fmap__(((lambda _coconut_lambda_arg_0: ([((  #281 (line in Coconut source)
                Output(lambda x: _unless(sealed, write(x)).__bind__(  #282 (line in Coconut source)
                    lambda sent: readTVar(sending).__fmap__(const(sent)))),  #283 (line in Coconut source)
                Input(alt(  #285 (line in Coconut source)
                    read.__fmap__(Just),  #286 (line in Coconut source)
                    readTVar(sealed).__bind__(check).__fmap__(const(nothing))  #287 (line in Coconut source)
                ).__bind__(lambda found: readTVar(receiving).__fmap__(const(found)))),  #288 (line in Coconut source)
                writeTVar(sealed, True))) for  #289 (line in Coconut source)
            [sending, receiving] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: sealed, ))))))  #281 (line in Coconut source)

    return _coconut_tail_call_of(_queue(buffer).__bind__)(_coconut_lambda_1)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn_)  #274 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _unless(sealed: TVar[bool], action: STM[T.Any]) -> STM[bool]:  #294 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(sealed).__bind__)(  #295 (line in Coconut source)
        lambda over: STM.__pure__(False) if over else action.__fmap__(const(True)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless)  #294 (line in Coconut source)


@do  #300 (line in Coconut source)
@_coconut_lazy_annotated  #301 (line in Coconut source)
async def _ends(seal: STM[Unit]) -> IO[(_coconut.typing.Tuple[TVar[Unit], TVar[Unit]])]:  #301 (line in Coconut source)
    """
    Two things that only the output and only the input refer to, either of which
    seals the mailbox as it goes away. That can be while this thread is in the
    middle of another transaction, so another thread does it.
    """  #306 (line in Coconut source)
    later = forkIO(atomically(seal))  #307 (line in Coconut source)
    sending = await newTVarIO(())  #308 (line in Coconut source)
    await mkWeakTVar(sending, later)  #309 (line in Coconut source)
    receiving = await newTVarIO(())  #310 (line in Coconut source)
    await mkWeakTVar(receiving, later)  #311 (line in Coconut source)
    return pure((sending, receiving))  #312 (line in Coconut source)



_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def withSpawn(buffer: Buffer[_coconut_typevar_A_13], use: _coconut.typing.Callable[[Mailbox[_coconut_typevar_A_13]], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #315 (line in Coconut source)
    """
    withSpawn :: Buffer a -> ((Output a, Input a) -> IO r) -> IO r
    -- the mailbox is sealed at the end
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(spawn_(buffer), _coconut_base_compose(_coconut.operator.itemgetter((2)), (atomically, 0, False)), lambda box: use(box[:2]))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSpawn)  #315 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #331 (line in Coconut source)
def withBuffer(  #323 (line in Coconut source)
    buffer: Buffer[_coconut_typevar_A_14],  #324 (line in Coconut source)
    use_output: _coconut.typing.Callable[[Output[_coconut_typevar_A_14]], IO[_coconut_typevar_L_0]],  #325 (line in Coconut source)
    use_input: _coconut.typing.Callable[[Input[_coconut_typevar_A_14]], IO[_coconut_typevar_R_1]]  #326 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut_typevar_L_0, _coconut_typevar_R_1])]:  #327 (line in Coconut source)
    """
    withBuffer :: Buffer a -> (Output a -> IO l) -> (Input a -> IO r) -> IO (l, r)
    -- does both at the same time. The mailbox is sealed once one is done
    """  #331 (line in Coconut source)
    if TYPE_CHECKING:  #332 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(concurrently(  #335 (line in Coconut source)
                finally_(use_output(output), atomically(seal)),  #336 (line in Coconut source)
                finally_(use_input(source), atomically(seal)))) for  #337 (line in Coconut source)
            [output, source, seal] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #335 (line in Coconut source)
    else:  #332 (line in Coconut source)
        @_coconut_tco  #332 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_set_name_output = _coconut.unmatched  #332 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #332 (line in Coconut source)
                _coconut_match_set_name_seal = _coconut.unmatched  #332 (line in Coconut source)
                output = _coconut.unmatched  #332 (line in Coconut source)
                source = _coconut.unmatched  #332 (line in Coconut source)
                seal = _coconut.unmatched  #332 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((output, source, seal))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #332 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 3)):  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((output, source, seal))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_match_temp_16[0]  #332 (line in Coconut source)
            _coconut_match_set_name_source = _coconut_match_temp_16[1]  #332 (line in Coconut source)
            _coconut_match_set_name_seal = _coconut_match_temp_16[2]  #332 (line in Coconut source)
            if _coconut_match_kwargs:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((output, source, seal))', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
            output = _coconut_match_set_name_output  #332 (line in Coconut source)
            source = _coconut_match_set_name_source  #332 (line in Coconut source)
            seal = _coconut_match_set_name_seal  #332 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #332 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((output, source, seal))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
            return _coconut_tail_call_of(concurrently)(  #335 (line in Coconut source)
                    finally_(use_output(output), atomically(seal)),  #336 (line in Coconut source)
                    finally_(use_input(source), atomically(seal)))  #337 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #332 (line in Coconut source)
        spawn_(buffer), _coconut_base_compose(_coconut.operator.itemgetter((2)),  #333 (line in Coconut source)
        (atomically, 0, False)),  #334 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(concurrently(  #335 (line in Coconut source)
            finally_(use_output(output), atomically(seal)),  #336 (line in Coconut source)
            finally_(use_input(source), atomically(seal)))) for  #337 (line in Coconut source)
        [output, source, seal] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBuffer)  #323 (line in Coconut source)


__all__ = [  #342 (line in Coconut source)
    "Input",  #343 (line in Coconut source)
    "Output",  #344 (line in Coconut source)
    "Mailbox",  #345 (line in Coconut source)
    "fromInput",  #346 (line in Coconut source)
    "toOutput",  #347 (line in Coconut source)
    "fromMailbox",  #348 (line in Coconut source)
    "toMailbox",  #349 (line in Coconut source)
    "send_",  #350 (line in Coconut source)
    "recv_",  #351 (line in Coconut source)
    "spawn",  #352 (line in Coconut source)
    "spawn_",  #353 (line in Coconut source)
    "withSpawn",  #354 (line in Coconut source)
    "withBuffer",  #355 (line in Coconut source)
    "Buffer",  #356 (line in Coconut source)
    "unbounded",  #357 (line in Coconut source)
    "bounded",  #358 (line in Coconut source)
    "latest",  #359 (line in Coconut source)
    "newest",  #360 (line in Coconut source)
    "forkIO",  #361 (line in Coconut source)
    "STM",  #362 (line in Coconut source)
    "atomically",  #363 (line in Coconut source)
    "performGC"]  #364 (line in Coconut source)
