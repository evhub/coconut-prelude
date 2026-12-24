#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a9c0218

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
    @_coconut_match_params('2 a, b', {"a": 'Maybe[int]', "b": 'Maybe[int]', "return": 'Maybe[int]'})  #96 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _longer', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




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
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #163 (line in Coconut source)
        else:  #160 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #160 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #160 (line in Coconut source)
                    a = _coconut_sentinel  #160 (line in Coconut source)
                    b = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #160 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4[0]  #160 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4[1]  #160 (line in Coconut source)
                if _coconut_match_kwargs:  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                a = _coconut_match_set_name_a  #160 (line in Coconut source)
                b = _coconut_match_set_name_b  #160 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #160 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
                return (b, min(a + b, _LONGEST))  #163 (line in Coconut source)

        return _coconut_lambda_1  #160 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(  #160 (line in Coconut source)
        lambda status: Just((  #161 (line in Coconut source)
            _coconut_iter_getitem(((iterate)(((lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: status, )))), (0, base))),  #163 (line in Coconut source)
            (status.rsIterNumber + 1)))[  #164 (line in Coconut source)
            0]))  #165 (line in Coconut source)


#: retryPolicyDefault :: Monad m => RetryPolicyM m
#: -- a constant 50ms delay, up to 5 times
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fibonacciBackoff)  #155 (line in Coconut source)


retryPolicyDefault = (mappend)(constantDelay(50000), limitRetries(5))  #172 (line in Coconut source)


def natTransformRetryPolicy(nat: _coconut.typing.Callable[[T.Any], T.Any], policy: RetryPolicyM) -> RetryPolicyM:  #175 (line in Coconut source)
    """
    natTransformRetryPolicy :: (forall a. m a -> n a) -> RetryPolicyM m -> RetryPolicyM n
    """  #178 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(policy.getRetryPolicyM, (nat, 0, False)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natTransformRetryPolicy)  #175 (line in Coconut source)


def _changed(  #182 (line in Coconut source)
    change: _coconut.typing.Callable[[RetryStatus, int], Maybe[int]],  #183 (line in Coconut source)
    policy: RetryPolicyM  #184 (line in Coconut source)
    ) -> RetryPolicyM:  #185 (line in Coconut source)
    """A policy with each of its delays changed, or turned into giving up."""  #186 (line in Coconut source)
    return RetryPolicyM(  #187 (line in Coconut source)
        lambda status: (fmap)(  #188 (line in Coconut source)
            _coconut_partial(maybe, nothing, _coconut_partial(change, status)),  #189 (line in Coconut source)
        policy.getRetryPolicyM(  #188 (line in Coconut source)
            status)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #182 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def limitRetriesByDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #194 (line in Coconut source)
    """
    limitRetriesByDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once a single delay would be limit or longer
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: nothing if delay >= limit else Just(delay), policy)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByDelay)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def limitRetriesByCumulativeDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #202 (line in Coconut source)
    """
    limitRetriesByCumulativeDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once all of the delays would be longer than limit together
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(  #207 (line in Coconut source)
        lambda status, delay: nothing if status.rsCumulativeDelay + delay > limit else Just(  #208 (line in Coconut source)
            delay),  #209 (line in Coconut source)
        policy)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByCumulativeDelay)  #202 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def capDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #215 (line in Coconut source)
    """
    capDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- keeps each delay down to limit
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: Just(min(limit, delay)), policy)  #220 (line in Coconut source)


# Applying them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capDelay)  #215 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def applyPolicy(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #226 (line in Coconut source)
    """
    applyPolicy :: Monad m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- the status of the next try, if there should be one
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(fmap, lambda delay: RetryStatus(  #231 (line in Coconut source)
        status.rsIterNumber + 1,  #232 (line in Coconut source)
        min(status.rsCumulativeDelay + delay, _LONGEST),  #233 (line in Coconut source)
        Just(delay))),  #234 (line in Coconut source)
        policy.getRetryPolicyM(status))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPolicy)  #226 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def applyAndDelay(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #238 (line in Coconut source)
    """
    applyAndDelay :: MonadIO m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- applyPolicy, and waits for as long as it says
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of((bind))(applyPolicy(policy, status), _coconut_partial(maybe, pure(nothing), _wait))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAndDelay)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _wait(status: RetryStatus) -> T.Any:  #246 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(liftIO(threadDelay(fromMaybe(0, status.rsPreviousDelay))), pure(Just(status)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #246 (line in Coconut source)


@deriving(Read)  #250 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RetryAction'))  #251 (line in Coconut source)
class _coconut_union_RetryAction(_coconut.union_base):  #251 (line in Coconut source)
    """
    data RetryAction = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay Int
    -- what to do about a failure: the policy always has the last word on when
    --  to stop, but its delay can be replaced
    """  #256 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    if TYPE_CHECKING:  #251 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DontRetry], _coconut.typing.Type[ConsultPolicy], _coconut.typing.Type[ConsultPolicyOverrideDelay]], ...]]'  #251 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RetryAction]]'  #251 (line in Coconut source)
    else:  #251 (line in Coconut source)
        _coconut_union_variants = ('DontRetry', 'ConsultPolicy', 'ConsultPolicyOverrideDelay')  #251 (line in Coconut source)
class DontRetry(_coconut_union_RetryAction, _coconut.collections.namedtuple("DontRetry", ()), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ()  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)

class ConsultPolicy(_coconut_union_RetryAction, _coconut.collections.namedtuple("ConsultPolicy", ()), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ()  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)

class ConsultPolicyOverrideDelay(_coconut_union_RetryAction, _coconut.typing.NamedTuple("ConsultPolicyOverrideDelay", [("delay", 'int')]), _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('delay',)  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        delay: int  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay,) = _coconut.data_field_getters(1)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay',))  #259 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    RetryAction = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    _coconut_union_RetryAction.__union_variants__ = (DontRetry, ConsultPolicy, ConsultPolicyOverrideDelay)  #251 (line in Coconut source)
    _coconut_union_RetryAction.__union__ = _coconut_union_RetryAction  #251 (line in Coconut source)
    RetryAction = _coconut_union_RetryAction  #251 (line in Coconut source)

def toRetryAction(retry: bool) -> RetryAction:  #262 (line in Coconut source)
    """
    toRetryAction :: Bool -> RetryAction
    """  #265 (line in Coconut source)
    return ConsultPolicy() if retry else DontRetry()  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRetryAction)  #262 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _go_on(policy: RetryPolicyM, status: RetryStatus, give_up: T.Any, again: _coconut.typing.Callable[[RetryStatus], T.Any], action: RetryAction) -> T.Any:  #269 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #269 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #269 (line in Coconut source)
            if _coconut.isinstance(action, DontRetry) or _coconut.isinstance(action, ConsultPolicy) or _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #269 (line in Coconut source)
                pass  #269 (line in Coconut source)
            else:  #269 (line in Coconut source)
                _coconut.match_must_be_total(action)  #269 (line in Coconut source)
        if _coconut.isinstance(action, DontRetry):  #278 (line in Coconut source)
            return give_up  #278 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicy):  #279 (line in Coconut source)
            return ((bind)(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again)))  #280 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #282 (line in Coconut source)
            delay = action.delay  #282 (line in Coconut source)
            return _go_on(  #283 (line in Coconut source)
                _changed(lambda _, _old: Just(delay), policy),  #284 (line in Coconut source)
                status,  #285 (line in Coconut source)
                give_up,  #286 (line in Coconut source)
                again,  #287 (line in Coconut source)
                ConsultPolicy())  #288 (line in Coconut source)


# By the result:


        raise _coconut.NotImplementedError  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('5 policy, status, give_up, again, action', {"policy": 'RetryPolicyM', "status": 'RetryStatus', "give_up": 'T.Any', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "action": 'RetryAction', "return": 'T.Any'})  #269 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #269 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        if not _coconut_match_check_1:  #278 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("give_up" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #278 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, DontRetry):  #278 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, DontRetry, 'DontRetry', 0)  #278 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_1 = True  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #278 (line in Coconut source)

                return give_up  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #279 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #279 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #279 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ConsultPolicy):  #279 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, ConsultPolicy, 'ConsultPolicy', 0)  #279 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #279 (line in Coconut source)
                status = _coconut_match_set_name_status  #279 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #279 (line in Coconut source)
                again = _coconut_match_set_name_again  #279 (line in Coconut source)

                return _coconut_tail_call_of((bind))(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again))  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #282 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #282 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #282 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #282 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #282 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #282 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ConsultPolicyOverrideDelay):  #282 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, ConsultPolicyOverrideDelay, 'ConsultPolicyOverrideDelay', 1)  #282 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_10[0]  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_1 = True  #282 (line in Coconut source)
            if _coconut_match_check_1:  #282 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #282 (line in Coconut source)
                status = _coconut_match_set_name_status  #282 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #282 (line in Coconut source)
                again = _coconut_match_set_name_again  #282 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #282 (line in Coconut source)

                return _coconut_tail_call_of(_go_on)(  #283 (line in Coconut source)
                    _changed(lambda _, _old: Just(delay), policy),  #284 (line in Coconut source)
                    status,  #285 (line in Coconut source)
                    give_up,  #286 (line in Coconut source)
                    again,  #287 (line in Coconut source)
                    ConsultPolicy())  #288 (line in Coconut source)






        if _coconut_match_check_1 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




@_coconut_tco  #295 (line in Coconut source)
def resumeRetryingDynamic(  #295 (line in Coconut source)
    status: RetryStatus,  #296 (line in Coconut source)
    policy: RetryPolicyM,  #297 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #298 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #299 (line in Coconut source)
    ) -> T.Any:  #300 (line in Coconut source)
    """
    resumeRetryingDynamic :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action(status)  #304 (line in Coconut source)
        , (lambda result: (bind)(check(status, result), _coconut_partial(_go_on,  #305 (line in Coconut source)
            policy,  #306 (line in Coconut source)
            status,  #307 (line in Coconut source)
            pure(result),  #308 (line in Coconut source)
            _coconut_complex_partial(resumeRetryingDynamic, {1: policy, 2: check, 3: action}, 4, ())))))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetryingDynamic)  #295 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def resumeRetrying(  #314 (line in Coconut source)
    status: RetryStatus,  #315 (line in Coconut source)
    policy: RetryPolicyM,  #316 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #317 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #318 (line in Coconut source)
    ) -> T.Any:  #319 (line in Coconut source)
    """
    resumeRetrying :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
    -- retrying, starting from a given status
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(resumeRetryingDynamic)(status, policy, _coconut_base_compose(check, (_coconut_partial(fmap, toRetryAction), 0, False)), action)  #324 (line in Coconut source)


#: retrying :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
#: -- runs an action again for as long as the check on its result says to and
#: --  the policy allows, and gives the last result
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetrying)  #314 (line in Coconut source)


retrying = _coconut_partial(resumeRetrying, defaultRetryStatus)  #330 (line in Coconut source)

#: retryingDynamic :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
#: -- retrying, where the check can also say how long to wait
retryingDynamic = _coconut_partial(resumeRetryingDynamic, defaultRetryStatus)  #334 (line in Coconut source)


# By exceptions:


if TYPE_CHECKING:  #340 (line in Coconut source)
    _Handlers = _coconut.TypeAliasType("_Handlers", '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]')  # type: _coconut.typing.TypeAlias  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    _Handlers = _coconut_type_alias('_Handlers', '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]', _coconut.globals())  #340 (line in Coconut source)



@_coconut_tco  #343 (line in Coconut source)
def _asked(handlers: _Handlers, status: RetryStatus, exc: BaseException) -> T.Any:  #343 (line in Coconut source)
    """What the first handler that catches exc says to do about it."""  #344 (line in Coconut source)
    return _coconut_tail_call_of(next((  #345 (line in Coconut source)
            h.handler  #347 (line in Coconut source)
            for h in (handler(status) for handler in handlers)  #348 (line in Coconut source)
            if (isinstance)(exc, _handled_type(h.handler))),  #349 (line in Coconut source)
        const(throwM(exc)))  #351 (line in Coconut source)
        )(exc)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #343 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def resumeRecoveringDynamic(  #355 (line in Coconut source)
    status: RetryStatus,  #356 (line in Coconut source)
    policy: RetryPolicyM,  #357 (line in Coconut source)
    handlers: _Handlers,  #358 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #359 (line in Coconut source)
    ) -> T.Any:  #360 (line in Coconut source)
    """
    resumeRecoveringDynamic :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
    """  #363 (line in Coconut source)
    _coconut_where_known_0 = tuple(handlers)  #365 (line in Coconut source)

    @_coconut_tco  #367 (line in Coconut source)
    def _coconut_where_go_0(restore: T.Any, current: RetryStatus) -> T.Any:  #367 (line in Coconut source)
        return _coconut_tail_call_of((bind))(try_(restore(action(current)), BaseException), _coconut_partial(_recovered,  #368 (line in Coconut source)
            policy, _coconut_where_known_0, current, _coconut_partial(_coconut_where_go_0, restore)))  #369 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T, "RetryStatus": lambda: RetryStatus})  #367 (line in Coconut source)


    return _coconut_tail_call_of(mask)(lambda restore: _coconut_where_go_0(restore, status))  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoveringDynamic)  #355 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def _recovered(policy: RetryPolicyM, handlers: _Handlers, status: RetryStatus, again: _coconut.typing.Callable[[RetryStatus], T.Any], result: Either[BaseException, T.Any]) -> T.Any:  #373 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #373 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #373 (line in Coconut source)
                pass  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                _coconut.match_must_be_total(result)  #373 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #381 (line in Coconut source)
            x = _coconut.fields_of(Right)(result)[0]  #381 (line in Coconut source)
            return pure(x)  #381 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #382 (line in Coconut source)
            exc = _coconut.fields_of(Left)(result)[0]  #382 (line in Coconut source)
            return (bind)(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #383 (line in Coconut source)


        raise _coconut.NotImplementedError  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('5 policy, handlers, status, again, result', {"policy": 'RetryPolicyM', "handlers": '_Handlers', "status": 'RetryStatus', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "result": 'Either[BaseException, T.Any]', "return": 'T.Any'})  #373 (line in Coconut source)
    def _recovered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        if not _coconut_match_check_2:  #381 (line in Coconut source)
            if _coconut_match_args_len == 5:  #381 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[4]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right):  #381 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_2 = True  #381 (line in Coconut source)
            if _coconut_match_check_2:  #381 (line in Coconut source)
                x = _coconut_match_set_name_x  #381 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #381 (line in Coconut source)

        if not _coconut_match_check_2:  #382 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("handlers" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_match_args[1]  #382 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[2]  #382 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #382 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left):  #382 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_14[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_2 = True  #382 (line in Coconut source)
            if _coconut_match_check_2:  #382 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #382 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #382 (line in Coconut source)
                status = _coconut_match_set_name_status  #382 (line in Coconut source)
                again = _coconut_match_set_name_again  #382 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #382 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #383 (line in Coconut source)



        if _coconut_match_check_2 is False:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recovered', _coconut_match_args, _coconut_match_kwargs)  #373 (line in Coconut source)




def _with_actions(handlers: _Handlers) -> _Handlers:  #386 (line in Coconut source)
    """Handlers that return RetryActions, from ones that return bools."""  #387 (line in Coconut source)
    return [_coconut_partial(_with_action, handler) for handler in handlers]  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_actions)  #386 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _with_action(  #391 (line in Coconut source)
    handler: _coconut.typing.Callable[[RetryStatus], Handler[T.Any]],  #392 (line in Coconut source)
    status: RetryStatus  #393 (line in Coconut source)
    ) -> Handler[T.Any]:  #394 (line in Coconut source)
    func = handler(status).handler  #395 (line in Coconut source)
    exc_type: T.Any = _handled_type(func)  #396 (line in Coconut source)
    @_coconut_tco  # type: ignore  #397 (line in Coconut source)
    def _coconut_lambda_2(exc: exc_type):  # type: ignore  #397 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(toRetryAction, func(exc))  # type: ignore  #397 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #397 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_2)  # type: ignore  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_action)  #391 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def resumeRecovering(  #400 (line in Coconut source)
    status: RetryStatus,  #401 (line in Coconut source)
    policy: RetryPolicyM,  #402 (line in Coconut source)
    handlers: _Handlers,  #403 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #404 (line in Coconut source)
    ) -> T.Any:  #405 (line in Coconut source)
    """
    resumeRecovering :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
    -- recovering, starting from a given status
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecoveringDynamic)(status, policy, _with_actions(handlers), action)  #410 (line in Coconut source)


#: recovering :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
#: -- runs an action again when it throws an exception for which the first
#: --  handler that catches it returns True, for as long as the policy allows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecovering)  #400 (line in Coconut source)


recovering = _coconut_partial(resumeRecovering, defaultRetryStatus)  #416 (line in Coconut source)

#: recoveringDynamic :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
#: -- recovering, where the handlers can also say how long to wait
recoveringDynamic = _coconut_partial(resumeRecoveringDynamic, defaultRetryStatus)  #420 (line in Coconut source)

#: skipAsyncExceptions :: MonadIO m => [RetryStatus -> Handler m Bool]
#: -- handlers to put before others, that never retry after an exception that
#: --  another thread threw
def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #425 (line in Coconut source)
    if TYPE_CHECKING:  #425 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #425 (line in Coconut source)
    else:  #425 (line in Coconut source)
        try: _ = _coconut_lambda_locals_1['_'] if '_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #425 (line in Coconut source)
        except _coconut.NameError: pass  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def _coconut_lambda_3(_: AsyncException):  #426 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #426 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #425 (line in Coconut source)




    return _coconut_lambda_3  #425 (line in Coconut source)

def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #425 (line in Coconut source)
    if TYPE_CHECKING:  #425 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #425 (line in Coconut source)
    else:  #425 (line in Coconut source)
        try: _ = _coconut_lambda_locals_2['_'] if '_' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #425 (line in Coconut source)
        except _coconut.NameError: pass  #425 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def _coconut_lambda_4(_: SomeAsyncException):  #427 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #427 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #425 (line in Coconut source)




    return _coconut_lambda_4  #425 (line in Coconut source)

skipAsyncExceptions: T.List[_coconut.typing.Callable[[RetryStatus], Handler[T.Any]]] = [  #425 (line in Coconut source)
    lambda _: Handler(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),  #426 (line in Coconut source)
    lambda _: Handler(_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))]  #427 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #425 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def resumeRecoverAll(  #431 (line in Coconut source)
    status: RetryStatus,  #432 (line in Coconut source)
    policy: RetryPolicyM,  #433 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #434 (line in Coconut source)
    ) -> T.Any:  #435 (line in Coconut source)
    """
    resumeRecoverAll :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> (RetryStatus -> m a) -> m a
    """  #438 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #442 (line in Coconut source)
        else:  #439 (line in Coconut source)
            try: _ = _coconut_lambda_locals_3['_'] if '_' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #439 (line in Coconut source)
            except _coconut.NameError: pass  #439 (line in Coconut source)
        @_coconut_tco  #439 (line in Coconut source)
        def _coconut_lambda_5(_: Exception):  #442 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #442 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #439 (line in Coconut source)
            lambda: {"Exception": lambda: Exception})  #442 (line in Coconut source)




        return _coconut_lambda_5  #439 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecovering)(  #439 (line in Coconut source)
        status,  #440 (line in Coconut source)
        policy,  #441 (line in Coconut source)
        [*skipAsyncExceptions, lambda _: Handler(_coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))],  #442 (line in Coconut source)
        action)  #443 (line in Coconut source)


#: recoverAll :: (MonadIO m, MonadMask m) => RetryPolicyM m -> (RetryStatus -> m a) -> m a
#: -- recovering, from any exception but the asynchronous ones
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoverAll)  #431 (line in Coconut source)


recoverAll = _coconut_partial(resumeRecoverAll, defaultRetryStatus)  #449 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def stepping(  #452 (line in Coconut source)
    policy: RetryPolicyM,  #453 (line in Coconut source)
    handlers: _Handlers,  #454 (line in Coconut source)
    schedule: _coconut.typing.Callable[[RetryStatus], T.Any],  #455 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any],  #456 (line in Coconut source)
    status: RetryStatus  #457 (line in Coconut source)
    ) -> T.Any:  #458 (line in Coconut source)
    """
    stepping :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m ()) -> (RetryStatus -> m a) -> RetryStatus -> m (Maybe a)
    -- recovering, one try at a time: if there should be another, gives the
    --  status for it to schedule, and returns Nothing
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(action(status), BaseException), _coconut_lambda_partial(either,  #464 (line in Coconut source)
        lambda exc: (bind)(_asked(handlers, status, exc),  #465 (line in Coconut source)
            (lambda retry: (bind)(applyPolicy(policy, status), _coconut_lambda_partial(maybe,  #466 (line in Coconut source)
                throwM(exc), lambda later: (seqM)(schedule(later), pure(nothing))))  #467 (line in Coconut source)
            if retry else throwM(exc))),  #468 (line in Coconut source)
        _coconut_base_compose(Just, (pure, 0, False))))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepping)  #452 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def retryOnError(  #474 (line in Coconut source)
    policy: RetryPolicyM,  #475 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #476 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #477 (line in Coconut source)
    ) -> T.Any:  #478 (line in Coconut source)
    """
    retryOnError :: (MonadIO m, MonadError e m) => RetryPolicyM m -> (RetryStatus -> e -> m Bool) -> (RetryStatus -> m a) -> m a
    -- for the errors of a MonadError, such as an ExceptT's
    """  #482 (line in Coconut source)
    @_coconut_tco  #483 (line in Coconut source)
    def _coconut_where_go_1(status: RetryStatus) -> T.Any:  #484 (line in Coconut source)
        if TYPE_CHECKING:  #485 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_go_on(  #490 (line in Coconut source)
                        policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for  #491 (line in Coconut source)
                    [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #490 (line in Coconut source)
        else:  #485 (line in Coconut source)
            @_coconut_tco  #485 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #485 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
                if TYPE_CHECKING:  #485 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut_sentinel  #485 (line in Coconut source)
                    _coconut_match_set_name_retry_it = _coconut_sentinel  #485 (line in Coconut source)
                    failure = _coconut_sentinel  #485 (line in Coconut source)
                    retry_it = _coconut_sentinel  #485 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #485 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #485 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #485 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_15[0]  #485 (line in Coconut source)
                _coconut_match_set_name_retry_it = _coconut_match_temp_15[1]  #485 (line in Coconut source)
                if _coconut_match_kwargs:  #485 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #485 (line in Coconut source)
                retry_it = _coconut_match_set_name_retry_it  #485 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #485 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((failure, retry_it))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)
                return _coconut_tail_call_of(_go_on)(  #490 (line in Coconut source)
                            policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))  #491 (line in Coconut source)

        return _coconut_tail_call_of((bind))(  #488 (line in Coconut source)
            catchError(  #485 (line in Coconut source)
            (fmap)(Right, action(status))  #486 (line in Coconut source)
            , lambda err: (fmap)(lambda retry: Left((err, retry)), check(status, err))),  #487 (line in Coconut source)
            _coconut_lambda_partial(either,  #488 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_go_on(  #490 (line in Coconut source)
                    policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for  #491 (line in Coconut source)
                [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #490 (line in Coconut source)
            pure))  #494 (line in Coconut source)


# Reports:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"RetryStatus": lambda: RetryStatus, "T": lambda: T})  #484 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_1)(defaultRetryStatus)  #483 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnError)  #474 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def logRetries(  #501 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], T.Any],  #502 (line in Coconut source)
    reporter: _coconut.typing.Callable[[bool, T.Any, RetryStatus], T.Any],  #503 (line in Coconut source)
    status: RetryStatus  #504 (line in Coconut source)
    ) -> Handler[T.Any]:  #505 (line in Coconut source)
    """
    logRetries :: (Monad m, Exception e) => (e -> m Bool) -> (Bool -> e -> RetryStatus -> m ()) -> RetryStatus -> Handler m Bool
    -- a handler that reports the exceptions of the type that test's parameter
    --  is annotated with, and whether they're retried:
    --  recovering(policy, [logRetries$(test, (b, e, s) => putStrLn(defaultLogMsg(b, e, s)))], action)
    """  #511 (line in Coconut source)
    exc_type: T.Any = _handled_type(test)  #512 (line in Coconut source)
    @_coconut_tco  # type: ignore  #513 (line in Coconut source)
    def _coconut_lambda_7(exc: exc_type):  # type: ignore  #513 (line in Coconut source)
        return _coconut_tail_call_of((bind))(test(exc), (lambda retry: (seqM)(reporter(retry, exc, status), pure(retry))))  # type: ignore  #513 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #513 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_7)  # type: ignore  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logRetries)  #501 (line in Coconut source)


def defaultLogMsg(retry: bool, exc: BaseException, status: RetryStatus) -> str:  #516 (line in Coconut source)
    """
    defaultLogMsg :: Exception e => Bool -> e -> RetryStatus -> String
    """  #519 (line in Coconut source)
    return f"[retry:{status.rsIterNumber}] Encountered {exc}. {'Retrying.' if retry else 'Crashing.'}"  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogMsg)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def simulatePolicy(n: int, policy: RetryPolicyM) -> T.Any:  #523 (line in Coconut source)
    """
    simulatePolicy :: Monad m => Int -> RetryPolicyM m -> m [(Int, Maybe Int)]
    -- what the policy says to the first n tries, without waiting
    """  #527 (line in Coconut source)
    if TYPE_CHECKING:  #528 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #529 (line in Coconut source)
    else:  #528 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #528 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_match_set_name_delays = _coconut_sentinel  #528 (line in Coconut source)
                delays = _coconut_sentinel  #528 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #529 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #528 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #528 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #528 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #528 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #528 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #528 (line in Coconut source)
            _coconut_match_set_name_delays = _coconut_match_temp_16[1]  #528 (line in Coconut source)
            if _coconut_match_kwargs:  #528 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #528 (line in Coconut source)
            delays = _coconut_match_set_name_delays  #528 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #528 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, delays))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #528 (line in Coconut source)
            return list(delays)  #529 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #528 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8),  #529 (line in Coconut source)
        foldM(_coconut_partial(_simulated, policy), (defaultRetryStatus, ()), range(n + 1)))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicy)  #523 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def _simulated(  #533 (line in Coconut source)
    policy: RetryPolicyM,  #534 (line in Coconut source)
    so_far: (_coconut.typing.Tuple[RetryStatus, T.Tuple[T.Any, ...]]),  #535 (line in Coconut source)
    i: int  #536 (line in Coconut source)
    ) -> T.Any:  #537 (line in Coconut source)
    _coconut_where_status_0, _coconut_where_delays_0 = so_far  #544 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda delay: (  #538 (line in Coconut source)
        RetryStatus(  #539 (line in Coconut source)
            i + 1, min(_coconut_where_status_0.rsCumulativeDelay + fromMaybe(0, delay), _LONGEST), delay),  #540 (line in Coconut source)
        (*_coconut_where_delays_0, (i, delay))),  #542 (line in Coconut source)
        policy.getRetryPolicyM(_coconut_where_status_0))  #538 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simulated)  #533 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def simulatePolicyPP(n: int, policy: RetryPolicyM) -> IO[Unit]:  #547 (line in Coconut source)
    """
    simulatePolicyPP :: Int -> RetryPolicyM IO -> IO ()
    -- prints what simulatePolicy gives
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of((bind))(((bind)(simulatePolicy(n, policy), _report)), IO.__pure__)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicyPP)  #547 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def _report(delays: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Maybe[int]])]) -> IO[Unit]:  #555 (line in Coconut source)
    if TYPE_CHECKING:  #556 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #556 (line in Coconut source)
    else:  #556 (line in Coconut source)
        @_coconut_tco  #556 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #556 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #556 (line in Coconut source)
                _coconut_match_set_name_delay = _coconut_sentinel  #556 (line in Coconut source)
                i = _coconut_sentinel  #556 (line in Coconut source)
                delay = _coconut_sentinel  #556 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #556 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #556 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #556 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_17[0]  #556 (line in Coconut source)
            _coconut_match_set_name_delay = _coconut_match_temp_17[1]  #556 (line in Coconut source)
            if _coconut_match_kwargs:  #556 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)
            i = _coconut_match_set_name_i  #556 (line in Coconut source)
            delay = _coconut_match_set_name_delay  #556 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #556 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, delay))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #556 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")  #556 (line in Coconut source)

    return _coconut_tail_call_of((seqM))(mapM_((((lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)), delays), putStrLn(  #556 (line in Coconut source)
        "Total cumulative delay would be: "  #557 (line in Coconut source)
        + _milliseconds(min(sum((fromMaybe(0, delay) for _, delay in delays)), _LONGEST))))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #555 (line in Coconut source)


def _milliseconds(delay: int) -> str:  #562 (line in Coconut source)
    return (f"{delay}us" if delay < 1000 else f"{delay / 1000}ms")  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_milliseconds)  #562 (line in Coconut source)


__all__ = [  #567 (line in Coconut source)
    "DontRetry",  #568 (line in Coconut source)
    "ConsultPolicy",  #569 (line in Coconut source)
    "ConsultPolicyOverrideDelay",  #570 (line in Coconut source)
    "Handler",  #571 (line in Coconut source)
    "RetryStatus",  #572 (line in Coconut source)
    "defaultRetryStatus",  #573 (line in Coconut source)
    "rsIterNumber",  #574 (line in Coconut source)
    "rsCumulativeDelay",  #575 (line in Coconut source)
    "rsPreviousDelay",  #576 (line in Coconut source)
    "rsIterNumberL",  #577 (line in Coconut source)
    "rsCumulativeDelayL",  #578 (line in Coconut source)
    "rsPreviousDelayL",  #579 (line in Coconut source)
    "RetryPolicyM",  #580 (line in Coconut source)
    "RetryPolicy",  #581 (line in Coconut source)
    "retryPolicy",  #582 (line in Coconut source)
    "limitRetries",  #583 (line in Coconut source)
    "constantDelay",  #584 (line in Coconut source)
    "exponentialBackoff",  #585 (line in Coconut source)
    "fullJitterBackoff",  #586 (line in Coconut source)
    "fibonacciBackoff",  #587 (line in Coconut source)
    "retryPolicyDefault",  #588 (line in Coconut source)
    "natTransformRetryPolicy",  #589 (line in Coconut source)
    "limitRetriesByDelay",  #590 (line in Coconut source)
    "limitRetriesByCumulativeDelay",  #591 (line in Coconut source)
    "capDelay",  #592 (line in Coconut source)
    "applyPolicy",  #593 (line in Coconut source)
    "applyAndDelay",  #594 (line in Coconut source)
    "RetryAction",  #595 (line in Coconut source)
    "toRetryAction",  #596 (line in Coconut source)
    "resumeRetryingDynamic",  #597 (line in Coconut source)
    "resumeRetrying",  #598 (line in Coconut source)
    "retrying",  #599 (line in Coconut source)
    "retryingDynamic",  #600 (line in Coconut source)
    "resumeRecoveringDynamic",  #601 (line in Coconut source)
    "resumeRecovering",  #602 (line in Coconut source)
    "recovering",  #603 (line in Coconut source)
    "recoveringDynamic",  #604 (line in Coconut source)
    "skipAsyncExceptions",  #605 (line in Coconut source)
    "resumeRecoverAll",  #606 (line in Coconut source)
    "recoverAll",  #607 (line in Coconut source)
    "stepping",  #608 (line in Coconut source)
    "retryOnError",  #609 (line in Coconut source)
    "logRetries",  #610 (line in Coconut source)
    "defaultLogMsg",  #611 (line in Coconut source)
    "simulatePolicy",  #612 (line in Coconut source)
    "simulatePolicyPP"]  #613 (line in Coconut source)
