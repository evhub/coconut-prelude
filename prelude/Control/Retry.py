#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaae48c07

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/Control/Retry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Retry (the retry package): running an action again when it fails, as
often as a policy says, with the delays it says:

    policy = exponentialBackoff(50000) <> limitRetries(5)

    # tries up to 6 times, with 50ms, 100ms, 200ms, ... in between
    recovering(policy, [_ => Handler(def (exc: ConnectionError) => pure(True))], _ => fetch(url))
    recoverAll(policy, _ => fetch(url))  # after any exception but an asynchronous one
    retrying(policy, (_, page) => pure(page == ""), _ => fetch(url))  # going by the result

Delays are in microseconds. These work in any monad with IO at the base, as
long as catch does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import liftIO  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import seqM  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #19 (line in Coconut source)
from prelude.base.deriving import Read  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.io import putStrLn  #20 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import either  #21 (line in Coconut source)
from prelude.base.types import maybe  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #32 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #33 (line in Coconut source)
from prelude.Control.Exception import Handler  #33 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #33 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #33 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #39 (line in Coconut source)
from prelude.Control.Monad import foldM  #40 (line in Coconut source)
from prelude.Control.Monad import mapM_  #40 (line in Coconut source)
from prelude.Control.Monad.Catch import mask  #41 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #41 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #41 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #42 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #42 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #43 (line in Coconut source)
from prelude.System.Random import randomRIO  #44 (line in Coconut source)


@deriving(Read)  #47 (line in Coconut source)
class RetryStatus(_coconut.typing.NamedTuple("RetryStatus", [("rsIterNumber", 'int'), ("rsCumulativeDelay", 'int'), ("rsPreviousDelay", 'Maybe[int]')])):  #48 (line in Coconut source)
    """
    data RetryStatus = RetryStatus
      { rsIterNumber :: Int, rsCumulativeDelay :: Int, rsPreviousDelay :: Maybe Int }
    -- how many retries there have been, and how long they waited
    """  #53 (line in Coconut source)


#: defaultRetryStatus :: RetryStatus
#: -- the status of the first try
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('rsIterNumber', 'rsCumulativeDelay', 'rsPreviousDelay')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        rsIterNumber: int  #48 (line in Coconut source)
        rsCumulativeDelay: int  #48 (line in Coconut source)
        rsPreviousDelay: Maybe[int]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsIterNumber, rsCumulativeDelay, rsPreviousDelay,) = _coconut.data_field_getters(3)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsIterNumber', 'rsCumulativeDelay', 'rsPreviousDelay'))  #48 (line in Coconut source)

defaultRetryStatus = RetryStatus(0, 0, nothing)  #58 (line in Coconut source)

rsIterNumber = ((lambda _coconut_obj: _coconut_obj.rsIterNumber) if TYPE_CHECKING else _coconut.operator.attrgetter("rsIterNumber"))  #60 (line in Coconut source)
rsCumulativeDelay = ((lambda _coconut_obj: _coconut_obj.rsCumulativeDelay) if TYPE_CHECKING else _coconut.operator.attrgetter("rsCumulativeDelay"))  #61 (line in Coconut source)
rsPreviousDelay = ((lambda _coconut_obj: _coconut_obj.rsPreviousDelay) if TYPE_CHECKING else _coconut.operator.attrgetter("rsPreviousDelay"))  #62 (line in Coconut source)

#: rsIterNumberL :: Lens' RetryStatus Int
rsIterNumberL = lens(rsIterNumber, lambda rs, n: rs._replace(rsIterNumber=n))  #65 (line in Coconut source)
#: rsCumulativeDelayL :: Lens' RetryStatus Int
rsCumulativeDelayL = lens(rsCumulativeDelay, lambda rs, n: rs._replace(rsCumulativeDelay=n))  #67 (line in Coconut source)
#: rsPreviousDelayL :: Lens' RetryStatus (Maybe Int)
rsPreviousDelayL = lens(rsPreviousDelay, lambda rs, n: rs._replace(rsPreviousDelay=n))  #69 (line in Coconut source)


class RetryPolicyM(_coconut.typing.NamedTuple("RetryPolicyM", [("getRetryPolicyM", '_coconut.typing.Callable[[RetryStatus], T.Any]')])):  #72 (line in Coconut source)
    """
    newtype RetryPolicyM m = RetryPolicyM { getRetryPolicyM :: RetryStatus -> m (Maybe Int) }
    -- how long to wait before trying again, or Nothing to give up. With two
    --  together, (<>), either can give up, and the longer delay is used
    """  #77 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('getRetryPolicyM',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        getRetryPolicyM: _coconut.typing.Callable[[RetryStatus], T.Any]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getRetryPolicyM,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    def __mappend__(self, other: RetryPolicyM) -> RetryPolicyM:  #78 (line in Coconut source)
        return RetryPolicyM(  #78 (line in Coconut source)
            lambda status: (bind)(self.getRetryPolicyM(status),  #79 (line in Coconut source)
                (lambda a: pure(nothing) if a == nothing else fmap(  #80 (line in Coconut source)
                    _coconut_partial(_longer, a), other.getRetryPolicyM(status)))))  #81 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def __mempty__() -> RetryPolicyM:  #87 (line in Coconut source)
        return _coconut_tail_call_of(constantDelay)(0)  #87 (line in Coconut source)


    def __repr__(self) -> str:  #89 (line in Coconut source)
        return "<RetryPolicyM>"  #89 (line in Coconut source)


#: type RetryPolicy = forall m. Monad m => RetryPolicyM m

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getRetryPolicyM',))  #89 (line in Coconut source)

RetryPolicy = RetryPolicyM  #93 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def _longer(a: Maybe[int], b: Maybe[int]) -> Maybe[int]:  #96 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut.isinstance(a, Just) and _coconut.isinstance(b, Just):  #98 (line in Coconut source)
            x = _coconut.fields_of(Just)(a)[0]  #98 (line in Coconut source)
            y = _coconut.fields_of(Just)(b)[0]  #98 (line in Coconut source)
            return Just(max(x, y))  #98 (line in Coconut source)
        return nothing  #99 (line in Coconut source)


#: (as in Haskell, a delay doesn't grow past the largest Int)
else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('2 a, b', {"a": 'Maybe[int]', "b": 'Maybe[int]', "return": 'Maybe[int]'})  #97 (line in Coconut source)
    def _longer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #98 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #98 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)
                y = _coconut_match_set_name_y  #98 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(x, y))  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2:  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)

                return nothing  #99 (line in Coconut source)




        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _longer:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




_LONGEST = 2**63 - 1  #103 (line in Coconut source)


# Policies:


def retryPolicy(func: _coconut.typing.Callable[[RetryStatus], Maybe[int]]) -> RetryPolicyM:  #109 (line in Coconut source)
    """
    retryPolicy :: Monad m => (RetryStatus -> Maybe Int) -> RetryPolicyM m
    -- a policy that has no effects of its own
    """  #113 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(func, (pure, 0, False)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryPolicy)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def limitRetries(n: int) -> RetryPolicyM:  #117 (line in Coconut source)
    """
    limitRetries :: Int -> RetryPolicy
    -- retries at once, up to n times
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: nothing if status.rsIterNumber >= n else Just(0))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetries)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def constantDelay(delay: int) -> RetryPolicyM:  #125 (line in Coconut source)
    """
    constantDelay :: Monad m => Int -> RetryPolicyM m
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(const(Just(delay)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constantDelay)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def exponentialBackoff(base: int) -> RetryPolicyM:  #132 (line in Coconut source)
    """
    exponentialBackoff :: Monad m => Int -> RetryPolicyM m
    -- twice as long each time
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: Just(_doubled(base, status.rsIterNumber)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialBackoff)  #132 (line in Coconut source)


def _doubled(base: int, n: int) -> int:  #140 (line in Coconut source)
    return min(base * 2**min(n, 64), _LONGEST)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doubled)  #140 (line in Coconut source)


def fullJitterBackoff(base: int) -> RetryPolicyM:  #143 (line in Coconut source)
    """
    fullJitterBackoff :: MonadIO m => Int -> RetryPolicyM m
    -- exponentialBackoff, with a random half of each delay, so that programs
    --  that failed together don't try again together
    """  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _coconut_lambda_0(status):  #150 (line in Coconut source)
        half = _doubled(base, status.rsIterNumber) // 2  #150 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda extra: Just(half + extra), liftIO(randomRIO((0, half))))  #151 (line in Coconut source)

    return RetryPolicyM(_coconut_lambda_0)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullJitterBackoff)  #143 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def fibonacciBackoff(base: int) -> RetryPolicyM:  #155 (line in Coconut source)
    """
    fibonacciBackoff :: Monad m => Int -> RetryPolicyM m
    -- each delay is the sum of the last two
    """  #159 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            status = _coconut.typing.cast(_coconut.typing.Any, None)  #160 (line in Coconut source)
        else:  #160 (line in Coconut source)
            try: status = _coconut_lambda_locals_0['status'] if 'status' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #160 (line in Coconut source)
            except _coconut.NameError: pass  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #160 (line in Coconut source)
        else:  #160 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
                _coconut_match_check_1 = False  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #160 (line in Coconut source)
                    a = _coconut_sentinel  #160 (line in Coconut source)
                    b = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
                if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #160 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #160 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_match_check_1:  #160 (line in Coconut source)
                    a = _coconut_match_set_name_a  #160 (line in Coconut source)
                    b = _coconut_match_set_name_b  #160 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #160 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'retryPolicy(status => Just((0, base) |> iterate$(def ((a, b)) => (b, min(a + b, _LONGEST))) |> .$[status.rsIterNumber + 1] |> .[0]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
                if _coconut_match_check_1 is False:  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('retryPolicy(status => Just((0, base) |> iterate$(def ((a, b)) => (b, min(a + b, _LONGEST))) |> .$[status.rsIterNumber + 1] |> .[0]))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                return (b, min(a + b, _LONGEST))  #160 (line in Coconut source)

        return _coconut_lambda_1  #160 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: Just((_coconut_iter_getitem(((iterate)(((lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: status, )))), (0, base))), (status.rsIterNumber + 1)))[0]))  #160 (line in Coconut source)


#: retryPolicyDefault :: Monad m => RetryPolicyM m
#: -- a constant 50ms delay, up to 5 times
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fibonacciBackoff)  #155 (line in Coconut source)


retryPolicyDefault = (mappend)(constantDelay(50000), limitRetries(5))  #165 (line in Coconut source)


def natTransformRetryPolicy(nat: _coconut.typing.Callable[[T.Any], T.Any], policy: RetryPolicyM) -> RetryPolicyM:  #168 (line in Coconut source)
    """
    natTransformRetryPolicy :: (forall a. m a -> n a) -> RetryPolicyM m -> RetryPolicyM n
    """  #171 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(policy.getRetryPolicyM, (nat, 0, False)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natTransformRetryPolicy)  #168 (line in Coconut source)


def _changed(  #175 (line in Coconut source)
    change: _coconut.typing.Callable[[RetryStatus, int], Maybe[int]],  #176 (line in Coconut source)
    policy: RetryPolicyM  #177 (line in Coconut source)
    ) -> RetryPolicyM:  #178 (line in Coconut source)
    """A policy with each of its delays changed, or turned into giving up."""  #179 (line in Coconut source)
    return RetryPolicyM(  #180 (line in Coconut source)
        lambda status: (fmap)(  #181 (line in Coconut source)
            _coconut_partial(maybe, nothing, _coconut_partial(change, status)),  #182 (line in Coconut source)
        policy.getRetryPolicyM(  #181 (line in Coconut source)
            status)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #175 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def limitRetriesByDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #187 (line in Coconut source)
    """
    limitRetriesByDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once a single delay would be limit or longer
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: nothing if delay >= limit else Just(delay), policy)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByDelay)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def limitRetriesByCumulativeDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #195 (line in Coconut source)
    """
    limitRetriesByCumulativeDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once all of the delays would be longer than limit together
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(  #200 (line in Coconut source)
        lambda status, delay: nothing if status.rsCumulativeDelay + delay > limit else Just(  #201 (line in Coconut source)
            delay),  #202 (line in Coconut source)
        policy)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByCumulativeDelay)  #195 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def capDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #208 (line in Coconut source)
    """
    capDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- keeps each delay down to limit
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: Just(min(limit, delay)), policy)  #213 (line in Coconut source)


# Applying them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capDelay)  #208 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def applyPolicy(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #219 (line in Coconut source)
    """
    applyPolicy :: Monad m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- the status of the next try, if there should be one
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(fmap, lambda delay: RetryStatus(  #224 (line in Coconut source)
        status.rsIterNumber + 1,  #225 (line in Coconut source)
        min(status.rsCumulativeDelay + delay, _LONGEST),  #226 (line in Coconut source)
        Just(delay))),  #227 (line in Coconut source)
        policy.getRetryPolicyM(status))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPolicy)  #219 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def applyAndDelay(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #231 (line in Coconut source)
    """
    applyAndDelay :: MonadIO m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- applyPolicy, and waits for as long as it says
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of((bind))(applyPolicy(policy, status), _coconut_partial(maybe, pure(nothing), _wait))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAndDelay)  #231 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _wait(status: RetryStatus) -> T.Any:  #239 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(liftIO(threadDelay(fromMaybe(0, status.rsPreviousDelay))), pure(Just(status)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #239 (line in Coconut source)


@deriving(Read)  #243 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RetryAction'))  #244 (line in Coconut source)
class _coconut_union_RetryAction(_coconut.union_base):  #244 (line in Coconut source)
    """
    data RetryAction = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay Int
    -- what to do about a failure: the policy always has the last word on when
    --  to stop, but its delay can be replaced
    """  #249 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DontRetry], _coconut.typing.Type[ConsultPolicy], _coconut.typing.Type[ConsultPolicyOverrideDelay]], ...]]'  #244 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RetryAction]]'  #244 (line in Coconut source)
    else:  #244 (line in Coconut source)
        _coconut_union_variants = ('DontRetry', 'ConsultPolicy', 'ConsultPolicyOverrideDelay')  #244 (line in Coconut source)
class DontRetry(_coconut_union_RetryAction, _coconut.collections.namedtuple("DontRetry", ()), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ()  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)

class ConsultPolicy(_coconut_union_RetryAction, _coconut.collections.namedtuple("ConsultPolicy", ()), _coconut.union_variant):  #251 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ()  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

class ConsultPolicyOverrideDelay(_coconut_union_RetryAction, _coconut.typing.NamedTuple("ConsultPolicyOverrideDelay", [("delay", 'int')]), _coconut.union_variant):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('delay',)  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        delay: int  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay,) = _coconut.data_field_getters(1)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay',))  #252 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    RetryAction = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    _coconut_union_RetryAction.__union_variants__ = (DontRetry, ConsultPolicy, ConsultPolicyOverrideDelay)  #244 (line in Coconut source)
    _coconut_union_RetryAction.__union__ = _coconut_union_RetryAction  #244 (line in Coconut source)
    RetryAction = _coconut_union_RetryAction  #244 (line in Coconut source)

def toRetryAction(retry: bool) -> RetryAction:  #255 (line in Coconut source)
    """
    toRetryAction :: Bool -> RetryAction
    """  #258 (line in Coconut source)
    return ConsultPolicy() if retry else DontRetry()  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRetryAction)  #255 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def _go_on(policy: RetryPolicyM, status: RetryStatus, give_up: T.Any, again: _coconut.typing.Callable[[RetryStatus], T.Any], action: RetryAction) -> T.Any:  #262 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #262 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #262 (line in Coconut source)
            if _coconut.isinstance(action, DontRetry) or _coconut.isinstance(action, ConsultPolicy) or _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #262 (line in Coconut source)
                pass  #262 (line in Coconut source)
            else:  #262 (line in Coconut source)
                _coconut.match_must_be_total(action)  #262 (line in Coconut source)
        if _coconut.isinstance(action, DontRetry):  #271 (line in Coconut source)
            return give_up  #271 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicy):  #272 (line in Coconut source)
            return ((bind)(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again)))  #273 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #275 (line in Coconut source)
            delay = action.delay  #275 (line in Coconut source)
            return _go_on(  #276 (line in Coconut source)
                _changed(lambda _, _old: Just(delay), policy),  #277 (line in Coconut source)
                status,  #278 (line in Coconut source)
                give_up,  #279 (line in Coconut source)
                again,  #280 (line in Coconut source)
                ConsultPolicy())  #281 (line in Coconut source)


# By the result:


        raise _coconut.NotImplementedError  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('5 policy, status, give_up, again, action', {"policy": 'RetryPolicyM', "status": 'RetryStatus', "give_up": 'T.Any', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "action": 'RetryAction', "return": 'T.Any'})  #263 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #262 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        if not _coconut_match_check_2:  #271 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("give_up" not in _coconut_match_kwargs):  #271 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #271 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, DontRetry):  #271 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, DontRetry, 'DontRetry', 0)  #271 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_2 = True  #271 (line in Coconut source)
            if _coconut_match_check_2:  #271 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #271 (line in Coconut source)

                return give_up  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #272 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #272 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #272 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #272 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #272 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ConsultPolicy):  #272 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, ConsultPolicy, 'ConsultPolicy', 0)  #272 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #272 (line in Coconut source)
                status = _coconut_match_set_name_status  #272 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #272 (line in Coconut source)
                again = _coconut_match_set_name_again  #272 (line in Coconut source)

                return _coconut_tail_call_of((bind))(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again))  #273 (line in Coconut source)

        if not _coconut_match_check_2:  #275 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #275 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #275 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #275 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ConsultPolicyOverrideDelay):  #275 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, ConsultPolicyOverrideDelay, 'ConsultPolicyOverrideDelay', 1)  #275 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_10[0]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_2 = True  #275 (line in Coconut source)
            if _coconut_match_check_2:  #275 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #275 (line in Coconut source)
                status = _coconut_match_set_name_status  #275 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #275 (line in Coconut source)
                again = _coconut_match_set_name_again  #275 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #275 (line in Coconut source)

                return _coconut_tail_call_of(_go_on)(  #276 (line in Coconut source)
                    _changed(lambda _, _old: Just(delay), policy),  #277 (line in Coconut source)
                    status,  #278 (line in Coconut source)
                    give_up,  #279 (line in Coconut source)
                    again,  #280 (line in Coconut source)
                    ConsultPolicy())  #281 (line in Coconut source)






        if _coconut_match_check_2 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on:', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def resumeRetryingDynamic(  #288 (line in Coconut source)
    status: RetryStatus,  #289 (line in Coconut source)
    policy: RetryPolicyM,  #290 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #291 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #292 (line in Coconut source)
    ) -> T.Any:  #293 (line in Coconut source)
    """
    resumeRetryingDynamic :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action(status)  #297 (line in Coconut source)
        , (lambda result: (bind)(check(status, result), _coconut_partial(_go_on,  #298 (line in Coconut source)
            policy,  #299 (line in Coconut source)
            status,  #300 (line in Coconut source)
            pure(result),  #301 (line in Coconut source)
            _coconut_complex_partial(resumeRetryingDynamic, {1: policy, 2: check, 3: action}, 4, ())))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetryingDynamic)  #288 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def resumeRetrying(  #307 (line in Coconut source)
    status: RetryStatus,  #308 (line in Coconut source)
    policy: RetryPolicyM,  #309 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #310 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #311 (line in Coconut source)
    ) -> T.Any:  #312 (line in Coconut source)
    """
    resumeRetrying :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
    -- retrying, starting from a given status
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(resumeRetryingDynamic)(status, policy, _coconut_base_compose(check, (_coconut_partial(fmap, toRetryAction), 0, False)), action)  #317 (line in Coconut source)


#: retrying :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
#: -- runs an action again for as long as the check on its result says to and
#: --  the policy allows, and gives the last result
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetrying)  #307 (line in Coconut source)


retrying = _coconut_partial(resumeRetrying, defaultRetryStatus)  #323 (line in Coconut source)

#: retryingDynamic :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
#: -- retrying, where the check can also say how long to wait
retryingDynamic = _coconut_partial(resumeRetryingDynamic, defaultRetryStatus)  #327 (line in Coconut source)


# By exceptions:


if TYPE_CHECKING:  #333 (line in Coconut source)
    _Handlers = _coconut.TypeAliasType("_Handlers", '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]')  # type: _coconut.typing.TypeAlias  #333 (line in Coconut source)
else:  #333 (line in Coconut source)
    _Handlers = _coconut_type_alias('_Handlers', '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]', _coconut.globals())  #333 (line in Coconut source)



@_coconut_tco  #336 (line in Coconut source)
def _asked(handlers: _Handlers, status: RetryStatus, exc: BaseException) -> T.Any:  #336 (line in Coconut source)
    """What the first handler that catches exc says to do about it."""  #337 (line in Coconut source)
    return _coconut_tail_call_of(next((  #338 (line in Coconut source)
            h.handler  #340 (line in Coconut source)
            for h in (handler(status) for handler in handlers)  #341 (line in Coconut source)
            if (isinstance)(exc, _handled_type(h.handler))),  #342 (line in Coconut source)
        const(throwM(exc)))  #344 (line in Coconut source)
        )(exc)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #336 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def resumeRecoveringDynamic(  #348 (line in Coconut source)
    status: RetryStatus,  #349 (line in Coconut source)
    policy: RetryPolicyM,  #350 (line in Coconut source)
    handlers: _Handlers,  #351 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #352 (line in Coconut source)
    ) -> T.Any:  #353 (line in Coconut source)
    """
    resumeRecoveringDynamic :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
    """  #356 (line in Coconut source)
    _coconut_where_known_0 = tuple(handlers)  #358 (line in Coconut source)

    @_coconut_tco  #360 (line in Coconut source)
    def _coconut_where_go_0(restore: T.Any, current: RetryStatus) -> T.Any:  #360 (line in Coconut source)
        return _coconut_tail_call_of((bind))(try_(restore(action(current)), BaseException), _coconut_partial(_recovered,  #361 (line in Coconut source)
            policy, _coconut_where_known_0, current, _coconut_partial(_coconut_where_go_0, restore)))  #362 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T, "RetryStatus": lambda: RetryStatus})  #360 (line in Coconut source)


    return _coconut_tail_call_of(mask)(lambda restore: _coconut_where_go_0(restore, status))  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoveringDynamic)  #348 (line in Coconut source)


if TYPE_CHECKING:  #366 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    def _recovered(policy: RetryPolicyM, handlers: _Handlers, status: RetryStatus, again: _coconut.typing.Callable[[RetryStatus], T.Any], result: Either[BaseException, T.Any]) -> T.Any:  #366 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #366 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #366 (line in Coconut source)
                pass  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(result)  #366 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #374 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #374 (line in Coconut source)
            return pure(x)  #374 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #375 (line in Coconut source)
            exc = _coconut.fields_of(Left)(result)[0]  #375 (line in Coconut source)
            return (bind)(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #376 (line in Coconut source)


        raise _coconut.NotImplementedError  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    @_coconut_match_params('5 policy, handlers, status, again, result', {"policy": 'RetryPolicyM', "handlers": '_Handlers', "status": 'RetryStatus', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "result": 'Either[BaseException, T.Any]', "return": 'T.Any'})  #367 (line in Coconut source)
    def _recovered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        if not _coconut_match_check_3:  #374 (line in Coconut source)
            if _coconut_match_args_len == 5:  #374 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[4]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right):  #374 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #374 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_3 = True  #374 (line in Coconut source)
            if _coconut_match_check_3:  #374 (line in Coconut source)
                x = _coconut_match_set_name_x  #374 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #374 (line in Coconut source)

        if not _coconut_match_check_3:  #375 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("handlers" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_match_args[1]  #375 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[2]  #375 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #375 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left):  #375 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_14[0]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_3 = True  #375 (line in Coconut source)
            if _coconut_match_check_3:  #375 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #375 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #375 (line in Coconut source)
                status = _coconut_match_set_name_status  #375 (line in Coconut source)
                again = _coconut_match_set_name_again  #375 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #375 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #376 (line in Coconut source)



        if _coconut_match_check_3 is False:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recovered:', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)




def _with_actions(handlers: _Handlers) -> _Handlers:  #379 (line in Coconut source)
    """Handlers that return RetryActions, from ones that return bools."""  #380 (line in Coconut source)
    return [_coconut_partial(_with_action, handler) for handler in handlers]  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_actions)  #379 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _with_action(  #384 (line in Coconut source)
    handler: _coconut.typing.Callable[[RetryStatus], Handler[T.Any]],  #385 (line in Coconut source)
    status: RetryStatus  #386 (line in Coconut source)
    ) -> Handler[T.Any]:  #387 (line in Coconut source)
    func = handler(status).handler  #388 (line in Coconut source)
    exc_type: T.Any = _handled_type(func)  #389 (line in Coconut source)
    @_coconut_tco  # type: ignore  #390 (line in Coconut source)
    def _coconut_lambda_2(exc: exc_type):  # type: ignore  #390 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(toRetryAction, func(exc))  # type: ignore  #390 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #390 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_2)  # type: ignore  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_action)  #384 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def resumeRecovering(  #393 (line in Coconut source)
    status: RetryStatus,  #394 (line in Coconut source)
    policy: RetryPolicyM,  #395 (line in Coconut source)
    handlers: _Handlers,  #396 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #397 (line in Coconut source)
    ) -> T.Any:  #398 (line in Coconut source)
    """
    resumeRecovering :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
    -- recovering, starting from a given status
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecoveringDynamic)(status, policy, _with_actions(handlers), action)  #403 (line in Coconut source)


#: recovering :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
#: -- runs an action again when it throws an exception for which the first
#: --  handler that catches it returns True, for as long as the policy allows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecovering)  #393 (line in Coconut source)


recovering = _coconut_partial(resumeRecovering, defaultRetryStatus)  #409 (line in Coconut source)

#: recoveringDynamic :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
#: -- recovering, where the handlers can also say how long to wait
recoveringDynamic = _coconut_partial(resumeRecoveringDynamic, defaultRetryStatus)  #413 (line in Coconut source)

#: skipAsyncExceptions :: MonadIO m => [RetryStatus -> Handler m Bool]
#: -- handlers to put before others, that never retry after an exception that
#: --  another thread threw
def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #418 (line in Coconut source)
    if TYPE_CHECKING:  #418 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #418 (line in Coconut source)
    else:  #418 (line in Coconut source)
        try: _ = _coconut_lambda_locals_1['_'] if '_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #418 (line in Coconut source)
        except _coconut.NameError: pass  #418 (line in Coconut source)
    @_coconut_tco  #418 (line in Coconut source)
    def _coconut_lambda_3(_: AsyncException):  #419 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #419 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #418 (line in Coconut source)



    return _coconut_lambda_3  #422 (line in Coconut source)
def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #422 (line in Coconut source)
    if TYPE_CHECKING:  #422 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #422 (line in Coconut source)
    else:  #422 (line in Coconut source)
        try: _ = _coconut_lambda_locals_2['_'] if '_' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #422 (line in Coconut source)
        except _coconut.NameError: pass  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def _coconut_lambda_4(_: SomeAsyncException):  #422 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #422 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #418 (line in Coconut source)



    return _coconut_lambda_4  #422 (line in Coconut source)
skipAsyncExceptions: T.List[_coconut.typing.Callable[[RetryStatus], Handler[T.Any]]] = [lambda _: Handler(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))), lambda _: Handler(_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))]  #422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #418 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def resumeRecoverAll(  #424 (line in Coconut source)
    status: RetryStatus,  #425 (line in Coconut source)
    policy: RetryPolicyM,  #426 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #427 (line in Coconut source)
    ) -> T.Any:  #428 (line in Coconut source)
    """
    resumeRecoverAll :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> (RetryStatus -> m a) -> m a
    """  #431 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #435 (line in Coconut source)
        else:  #432 (line in Coconut source)
            try: _ = _coconut_lambda_locals_3['_'] if '_' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #432 (line in Coconut source)
            except _coconut.NameError: pass  #432 (line in Coconut source)
        @_coconut_tco  #432 (line in Coconut source)
        def _coconut_lambda_5(_: Exception):  #435 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #435 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #432 (line in Coconut source)
            lambda: {"Exception": lambda: Exception})  #435 (line in Coconut source)



        return _coconut_lambda_5  #438 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecovering)(  #432 (line in Coconut source)
        status,  #433 (line in Coconut source)
        policy,  #434 (line in Coconut source)
        [*skipAsyncExceptions, lambda _: Handler(_coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))],  #435 (line in Coconut source)
        action)  #436 (line in Coconut source)


#: recoverAll :: (MonadIO m, MonadMask m) => RetryPolicyM m -> (RetryStatus -> m a) -> m a
#: -- recovering, from any exception but the asynchronous ones
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoverAll)  #424 (line in Coconut source)


recoverAll = _coconut_partial(resumeRecoverAll, defaultRetryStatus)  #442 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def stepping(  #445 (line in Coconut source)
    policy: RetryPolicyM,  #446 (line in Coconut source)
    handlers: _Handlers,  #447 (line in Coconut source)
    schedule: _coconut.typing.Callable[[RetryStatus], T.Any],  #448 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any],  #449 (line in Coconut source)
    status: RetryStatus  #450 (line in Coconut source)
    ) -> T.Any:  #451 (line in Coconut source)
    """
    stepping :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m ()) -> (RetryStatus -> m a) -> RetryStatus -> m (Maybe a)
    -- recovering, one try at a time: if there should be another, gives the
    --  status for it to schedule, and returns Nothing
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(action(status), BaseException), _coconut_lambda_partial(either,  #457 (line in Coconut source)
        lambda exc: (bind)(_asked(handlers, status, exc),  #458 (line in Coconut source)
            (lambda retry: (bind)(applyPolicy(policy, status), _coconut_lambda_partial(maybe,  #459 (line in Coconut source)
                throwM(exc), lambda later: (seqM)(schedule(later), pure(nothing))))  #460 (line in Coconut source)
            if retry else throwM(exc))),  #461 (line in Coconut source)
        _coconut_base_compose(Just, (pure, 0, False))))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepping)  #445 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def retryOnError(  #467 (line in Coconut source)
    policy: RetryPolicyM,  #468 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #469 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #470 (line in Coconut source)
    ) -> T.Any:  #471 (line in Coconut source)
    """
    retryOnError :: (MonadIO m, MonadError e m) => RetryPolicyM m -> (RetryStatus -> e -> m Bool) -> (RetryStatus -> m a) -> m a
    -- for the errors of a MonadError, such as an ExceptT's
    """  #475 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def _coconut_where_go_1(status: RetryStatus) -> T.Any:  #477 (line in Coconut source)
        if TYPE_CHECKING:  #478 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_go_on(policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #481 (line in Coconut source)
        else:  #478 (line in Coconut source)
            @_coconut_tco  #478 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #478 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)
                _coconut_match_check_4 = False  #478 (line in Coconut source)
                if TYPE_CHECKING:  #478 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut_sentinel  #478 (line in Coconut source)
                    _coconut_match_set_name_retry_it = _coconut_sentinel  #478 (line in Coconut source)
                    failure = _coconut_sentinel  #478 (line in Coconut source)
                    retry_it = _coconut_sentinel  #478 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
                if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #478 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #478 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_15[0]  #478 (line in Coconut source)
                        _coconut_match_set_name_retry_it = _coconut_match_temp_15[1]  #478 (line in Coconut source)
                        if not _coconut_match_kwargs:  #478 (line in Coconut source)
                            _coconut_match_check_4 = True  #478 (line in Coconut source)
                if _coconut_match_check_4:  #478 (line in Coconut source)
                    failure = _coconut_match_set_name_failure  #478 (line in Coconut source)
                    retry_it = _coconut_match_set_name_retry_it  #478 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #478 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((failure, retry_it)) => _go_on(policy, status, throwError(failure), go, toRetryAction(retry_it))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #478 (line in Coconut source)
                if _coconut_match_check_4 is False:  #478 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((failure, retry_it)) => _go_on(policy, status, throwError(failure), go, toRetryAction(retry_it))),', _coconut_match_args, _coconut_match_kwargs)  #478 (line in Coconut source)
                return _coconut_tail_call_of(_go_on)(policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))  #481 (line in Coconut source)

        return _coconut_tail_call_of((bind))(  #480 (line in Coconut source)
            catchError(  #478 (line in Coconut source)
            (fmap)(Right, action(status)), lambda err: (fmap)(lambda retry: Left((err, retry)), check(status, err))),  #479 (line in Coconut source)
            _coconut_lambda_partial(either,  #480 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_go_on(policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #481 (line in Coconut source)
            pure))  #482 (line in Coconut source)


# Reports:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"RetryStatus": lambda: RetryStatus, "T": lambda: T})  #477 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_1)(defaultRetryStatus)  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnError)  #467 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def logRetries(  #489 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], T.Any],  #490 (line in Coconut source)
    reporter: _coconut.typing.Callable[[bool, T.Any, RetryStatus], T.Any],  #491 (line in Coconut source)
    status: RetryStatus  #492 (line in Coconut source)
    ) -> Handler[T.Any]:  #493 (line in Coconut source)
    """
    logRetries :: (Monad m, Exception e) => (e -> m Bool) -> (Bool -> e -> RetryStatus -> m ()) -> RetryStatus -> Handler m Bool
    -- a handler that reports the exceptions of the type that test's parameter
    --  is annotated with, and whether they're retried:
    --  recovering(policy, [logRetries$(test, (b, e, s) => putStrLn(defaultLogMsg(b, e, s)))], action)
    """  #499 (line in Coconut source)
    exc_type: T.Any = _handled_type(test)  #500 (line in Coconut source)
    @_coconut_tco  # type: ignore  #501 (line in Coconut source)
    def _coconut_lambda_7(exc: exc_type):  # type: ignore  #501 (line in Coconut source)
        return _coconut_tail_call_of((bind))(test(exc), (lambda retry: (seqM)(reporter(retry, exc, status), pure(retry))))  # type: ignore  #501 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #501 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_7)  # type: ignore  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logRetries)  #489 (line in Coconut source)


def defaultLogMsg(retry: bool, exc: BaseException, status: RetryStatus) -> str:  #504 (line in Coconut source)
    """
    defaultLogMsg :: Exception e => Bool -> e -> RetryStatus -> String
    """  #507 (line in Coconut source)
    return f"[retry:{status.rsIterNumber}] Encountered {exc}. {'Retrying.' if retry else 'Crashing.'}"  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogMsg)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def simulatePolicy(n: int, policy: RetryPolicyM) -> T.Any:  #511 (line in Coconut source)
    """
    simulatePolicy :: Monad m => Int -> RetryPolicyM m -> m [(Int, Maybe Int)]
    -- what the policy says to the first n tries, without waiting
    """  #515 (line in Coconut source)
    if TYPE_CHECKING:  #516 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #516 (line in Coconut source)
    else:  #516 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #516 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)
            _coconut_match_check_5 = False  #516 (line in Coconut source)
            if TYPE_CHECKING:  #516 (line in Coconut source)
                _coconut_match_set_name_delays = _coconut_sentinel  #516 (line in Coconut source)
                delays = _coconut_sentinel  #516 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #516 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
            if _coconut_match_args_len == 1:  #516 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #516 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #516 (line in Coconut source)
                    _coconut_match_set_name_delays = _coconut_match_temp_16[1]  #516 (line in Coconut source)
                    if not _coconut_match_kwargs:  #516 (line in Coconut source)
                        _coconut_match_check_5 = True  #516 (line in Coconut source)
            if _coconut_match_check_5:  #516 (line in Coconut source)
                delays = _coconut_match_set_name_delays  #516 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #516 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'foldM(_simulated$(policy), (defaultRetryStatus, ()), range(n + 1)) |> fmap$(def ((_, delays)) => list(delays))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #516 (line in Coconut source)
            if _coconut_match_check_5 is False:  #516 (line in Coconut source)
                raise _coconut_FunctionMatchError('foldM(_simulated$(policy), (defaultRetryStatus, ()), range(n + 1)) |> fmap$(def ((_, delays)) => list(delays))', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)
            return list(delays)  #516 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8), foldM(_coconut_partial(_simulated, policy), (defaultRetryStatus, ()), range(n + 1)))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicy)  #511 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def _simulated(policy: RetryPolicyM, so_far: (_coconut.typing.Tuple[RetryStatus, T.Tuple[T.Any, ...]]), i: int) -> T.Any:  #519 (line in Coconut source)
    _coconut_where_status_0, _coconut_where_delays_0 = so_far  #524 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda delay: (  #520 (line in Coconut source)
        RetryStatus(i + 1, min(_coconut_where_status_0.rsCumulativeDelay + fromMaybe(0, delay), _LONGEST), delay),  #521 (line in Coconut source)
        (*_coconut_where_delays_0, (i, delay))),  #522 (line in Coconut source)
        policy.getRetryPolicyM(_coconut_where_status_0))  #520 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simulated)  #519 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def simulatePolicyPP(n: int, policy: RetryPolicyM) -> IO[Unit]:  #527 (line in Coconut source)
    """
    simulatePolicyPP :: Int -> RetryPolicyM IO -> IO ()
    -- prints what simulatePolicy gives
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of((bind))(((bind)(simulatePolicy(n, policy), _report)), IO.__pure__)  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicyPP)  #527 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _report(delays: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Maybe[int]])]) -> IO[Unit]:  #535 (line in Coconut source)
    if TYPE_CHECKING:  #536 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #536 (line in Coconut source)
    else:  #536 (line in Coconut source)
        @_coconut_tco  #536 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #536 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #536 (line in Coconut source)
            _coconut_match_check_6 = False  #536 (line in Coconut source)
            if TYPE_CHECKING:  #536 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #536 (line in Coconut source)
                _coconut_match_set_name_delay = _coconut_sentinel  #536 (line in Coconut source)
                i = _coconut_sentinel  #536 (line in Coconut source)
                delay = _coconut_sentinel  #536 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #536 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #536 (line in Coconut source)
            if _coconut_match_args_len == 1:  #536 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #536 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #536 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_17[0]  #536 (line in Coconut source)
                    _coconut_match_set_name_delay = _coconut_match_temp_17[1]  #536 (line in Coconut source)
                    if not _coconut_match_kwargs:  #536 (line in Coconut source)
                        _coconut_match_check_6 = True  #536 (line in Coconut source)
            if _coconut_match_check_6:  #536 (line in Coconut source)
                i = _coconut_match_set_name_i  #536 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #536 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #536 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'mapM_((def ((i, delay)) => putStrLn(f"{i}: {maybe(\'Inhibit\', _milliseconds, delay)}")), delays) `seqM` putStrLn(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #536 (line in Coconut source)
            if _coconut_match_check_6 is False:  #536 (line in Coconut source)
                raise _coconut_FunctionMatchError('mapM_((def ((i, delay)) => putStrLn(f"{i}: {maybe(\'Inhibit\', _milliseconds, delay)}")), delays) `seqM` putStrLn(', _coconut_match_args, _coconut_match_kwargs)  #536 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")  #536 (line in Coconut source)

    return _coconut_tail_call_of((seqM))(mapM_((((lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)), delays), putStrLn(  #536 (line in Coconut source)
        "Total cumulative delay would be: "  #537 (line in Coconut source)
        + _milliseconds(min(sum((fromMaybe(0, delay) for _, delay in delays)), _LONGEST))))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #535 (line in Coconut source)


def _milliseconds(delay: int) -> str:  #542 (line in Coconut source)
    return (f"{delay}us" if delay < 1000 else f"{delay / 1000}ms")  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_milliseconds)  #542 (line in Coconut source)


__all__ = [  #547 (line in Coconut source)
    "DontRetry",  #548 (line in Coconut source)
    "ConsultPolicy",  #549 (line in Coconut source)
    "ConsultPolicyOverrideDelay",  #550 (line in Coconut source)
    "Handler",  #551 (line in Coconut source)
    "RetryStatus",  #552 (line in Coconut source)
    "defaultRetryStatus",  #553 (line in Coconut source)
    "rsIterNumber",  #554 (line in Coconut source)
    "rsCumulativeDelay",  #555 (line in Coconut source)
    "rsPreviousDelay",  #556 (line in Coconut source)
    "rsIterNumberL",  #557 (line in Coconut source)
    "rsCumulativeDelayL",  #558 (line in Coconut source)
    "rsPreviousDelayL",  #559 (line in Coconut source)
    "RetryPolicyM",  #560 (line in Coconut source)
    "RetryPolicy",  #561 (line in Coconut source)
    "retryPolicy",  #562 (line in Coconut source)
    "limitRetries",  #563 (line in Coconut source)
    "constantDelay",  #564 (line in Coconut source)
    "exponentialBackoff",  #565 (line in Coconut source)
    "fullJitterBackoff",  #566 (line in Coconut source)
    "fibonacciBackoff",  #567 (line in Coconut source)
    "retryPolicyDefault",  #568 (line in Coconut source)
    "natTransformRetryPolicy",  #569 (line in Coconut source)
    "limitRetriesByDelay",  #570 (line in Coconut source)
    "limitRetriesByCumulativeDelay",  #571 (line in Coconut source)
    "capDelay",  #572 (line in Coconut source)
    "applyPolicy",  #573 (line in Coconut source)
    "applyAndDelay",  #574 (line in Coconut source)
    "RetryAction",  #575 (line in Coconut source)
    "toRetryAction",  #576 (line in Coconut source)
    "resumeRetryingDynamic",  #577 (line in Coconut source)
    "resumeRetrying",  #578 (line in Coconut source)
    "retrying",  #579 (line in Coconut source)
    "retryingDynamic",  #580 (line in Coconut source)
    "resumeRecoveringDynamic",  #581 (line in Coconut source)
    "resumeRecovering",  #582 (line in Coconut source)
    "recovering",  #583 (line in Coconut source)
    "recoveringDynamic",  #584 (line in Coconut source)
    "skipAsyncExceptions",  #585 (line in Coconut source)
    "resumeRecoverAll",  #586 (line in Coconut source)
    "recoverAll",  #587 (line in Coconut source)
    "stepping",  #588 (line in Coconut source)
    "retryOnError",  #589 (line in Coconut source)
    "logRetries",  #590 (line in Coconut source)
    "defaultLogMsg",  #591 (line in Coconut source)
    "simulatePolicy",  #592 (line in Coconut source)
    "simulatePolicyPP"]  #593 (line in Coconut source)
