#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb7b1e7a0

# Compiled with Coconut version 3.4.0-post_dev130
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
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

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
class RetryStatus(_coconut.NamedTuple("RetryStatus", [("rsIterNumber", 'int'), ("rsCumulativeDelay", 'int'), ("rsPreviousDelay", 'Maybe[int]')])):  #48 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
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


class RetryPolicyM(_coconut.NamedTuple("RetryPolicyM", [("getRetryPolicyM", '_coconut.typing.Callable[[RetryStatus], T.Any]')])):  #72 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        getRetryPolicyM: _coconut.typing.Callable[[RetryStatus], T.Any]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getRetryPolicyM,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    def __mappend__(self, other: RetryPolicyM) -> RetryPolicyM:  #79 (line in Coconut source)
        return RetryPolicyM(  #79 (line in Coconut source)
            lambda status: (bind)(self.getRetryPolicyM(status),  #80 (line in Coconut source)
                (lambda a: pure(nothing) if a == nothing else fmap(  #81 (line in Coconut source)
                    _coconut_partial(_longer, a), other.getRetryPolicyM(status)))))  #82 (line in Coconut source)


    @staticmethod  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def __mempty__() -> RetryPolicyM:  #88 (line in Coconut source)
        return _coconut_tail_call_of(constantDelay)(0)  #88 (line in Coconut source)


    def __repr__(self) -> str:  #90 (line in Coconut source)
        return "<RetryPolicyM>"  #90 (line in Coconut source)


    #: type RetryPolicy = forall m. Monad m => RetryPolicyM m

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getRetryPolicyM',))  #90 (line in Coconut source)

RetryPolicy = RetryPolicyM  #94 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _longer(a: Maybe[int], b: Maybe[int]) -> Maybe[int]:  #97 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        if _coconut.isinstance(a, Just) and _coconut.isinstance(b, Just):  #99 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(a))[0]  #99 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Just)(b))[0]  #99 (line in Coconut source)
            return Just(max(x, y))  #99 (line in Coconut source)
        return nothing  #100 (line in Coconut source)


#: (as in Haskell, a delay doesn't grow past the largest Int)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('2 a, b', {"a": 'Maybe[int]', "b": 'Maybe[int]', "return": 'Maybe[int]'})  #97 (line in Coconut source)
    def _longer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2:  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #99 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just)) and (_coconut.isinstance(_coconut_match_temp_1, Just)):  #99 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #99 (line in Coconut source)
                        _coconut_match_check_0 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)
                y = _coconut_match_set_name_y  #99 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(x, y))  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)

                return nothing  #100 (line in Coconut source)




        if not _coconut_match_check_0:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _longer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #97 (line in Coconut source)




_LONGEST = 2**63 - 1  #104 (line in Coconut source)


# Policies:


def retryPolicy(func: _coconut.typing.Callable[[RetryStatus], Maybe[int]]) -> RetryPolicyM:  #110 (line in Coconut source)
    """
    retryPolicy :: Monad m => (RetryStatus -> Maybe Int) -> RetryPolicyM m
    -- a policy that has no effects of its own
    """  #114 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(func, (pure, 0, False)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryPolicy)  #110 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def limitRetries(n: int) -> RetryPolicyM:  #118 (line in Coconut source)
    """
    limitRetries :: Int -> RetryPolicy
    -- retries at once, up to n times
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: nothing if status.rsIterNumber >= n else Just(0))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetries)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def constantDelay(delay: int) -> RetryPolicyM:  #126 (line in Coconut source)
    """
    constantDelay :: Monad m => Int -> RetryPolicyM m
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(const(Just(delay)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constantDelay)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def exponentialBackoff(base: int) -> RetryPolicyM:  #133 (line in Coconut source)
    """
    exponentialBackoff :: Monad m => Int -> RetryPolicyM m
    -- twice as long each time
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: Just(_doubled(base, status.rsIterNumber)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialBackoff)  #133 (line in Coconut source)


def _doubled(base: int, n: int) -> int:  #141 (line in Coconut source)
    return min(base * 2**min(n, 64), _LONGEST)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doubled)  #141 (line in Coconut source)


def fullJitterBackoff(base: int) -> RetryPolicyM:  #144 (line in Coconut source)
    """
    fullJitterBackoff :: MonadIO m => Int -> RetryPolicyM m
    -- exponentialBackoff, with a random half of each delay, so that programs
    --  that failed together don't try again together
    """  #149 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    def _coconut_lambda_0(status):  #151 (line in Coconut source)
        half = _doubled(base, status.rsIterNumber) // 2  #151 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda extra: Just(half + extra), liftIO(randomRIO((0, half))))  #152 (line in Coconut source)

    return RetryPolicyM(_coconut_lambda_0)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullJitterBackoff)  #144 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def fibonacciBackoff(base: int) -> RetryPolicyM:  #156 (line in Coconut source)
    """
    fibonacciBackoff :: Monad m => Int -> RetryPolicyM m
    -- each delay is the sum of the last two
    """  #160 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            status = _coconut.typing.cast(_coconut.typing.Any, None)  #161 (line in Coconut source)
        else:  #161 (line in Coconut source)
            try: status = _coconut_lambda_locals_0['status'] if 'status' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #161 (line in Coconut source)
            except _coconut.NameError: pass  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #164 (line in Coconut source)
        else:  #161 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #161 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #161 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #161 (line in Coconut source)
                    a = _coconut_sentinel  #161 (line in Coconut source)
                    b = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #161 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #161 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #161 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4[0]  #161 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4[1]  #161 (line in Coconut source)
                if _coconut_match_kwargs:  #161 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)
                a = _coconut_match_set_name_a  #161 (line in Coconut source)
                b = _coconut_match_set_name_b  #161 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #161 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)
                return (b, min(a + b, _LONGEST))  #164 (line in Coconut source)

        return _coconut_lambda_1  #161 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(  #161 (line in Coconut source)
        lambda status: Just((  #162 (line in Coconut source)
            _coconut_iter_getitem(((iterate)(((lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: status, )))), (0, base))),  #164 (line in Coconut source)
            (status.rsIterNumber + 1)))[  #165 (line in Coconut source)
            0]))  #166 (line in Coconut source)


#: retryPolicyDefault :: Monad m => RetryPolicyM m
#: -- a constant 50ms delay, up to 5 times
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fibonacciBackoff)  #156 (line in Coconut source)


retryPolicyDefault = (mappend)(constantDelay(50000), limitRetries(5))  #173 (line in Coconut source)


def natTransformRetryPolicy(nat: _coconut.typing.Callable[[T.Any], T.Any], policy: RetryPolicyM) -> RetryPolicyM:  #176 (line in Coconut source)
    """
    natTransformRetryPolicy :: (forall a. m a -> n a) -> RetryPolicyM m -> RetryPolicyM n
    """  #179 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(policy.getRetryPolicyM, (nat, 0, False)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natTransformRetryPolicy)  #176 (line in Coconut source)


def _changed(  #183 (line in Coconut source)
    change: _coconut.typing.Callable[[RetryStatus, int], Maybe[int]],  #184 (line in Coconut source)
    policy: RetryPolicyM  #185 (line in Coconut source)
    ) -> RetryPolicyM:  #186 (line in Coconut source)
    """A policy with each of its delays changed, or turned into giving up."""  #187 (line in Coconut source)
    return RetryPolicyM(  #188 (line in Coconut source)
        lambda status: (fmap)(  #189 (line in Coconut source)
            _coconut_partial(maybe, nothing, _coconut_partial(change, status)),  #190 (line in Coconut source)
        policy.getRetryPolicyM(  #189 (line in Coconut source)
            status)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #183 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def limitRetriesByDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #195 (line in Coconut source)
    """
    limitRetriesByDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once a single delay would be limit or longer
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: nothing if delay >= limit else Just(delay), policy)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByDelay)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def limitRetriesByCumulativeDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #203 (line in Coconut source)
    """
    limitRetriesByCumulativeDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once all of the delays would be longer than limit together
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(  #208 (line in Coconut source)
        lambda status, delay: nothing if status.rsCumulativeDelay + delay > limit else Just(  #209 (line in Coconut source)
            delay),  #210 (line in Coconut source)
        policy)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByCumulativeDelay)  #203 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def capDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #216 (line in Coconut source)
    """
    capDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- keeps each delay down to limit
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: Just(min(limit, delay)), policy)  #221 (line in Coconut source)


# Applying them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capDelay)  #216 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def applyPolicy(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #227 (line in Coconut source)
    """
    applyPolicy :: Monad m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- the status of the next try, if there should be one
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(fmap, lambda delay: RetryStatus(  #232 (line in Coconut source)
        status.rsIterNumber + 1,  #233 (line in Coconut source)
        min(status.rsCumulativeDelay + delay, _LONGEST),  #234 (line in Coconut source)
        Just(delay))),  #235 (line in Coconut source)
        policy.getRetryPolicyM(status))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPolicy)  #227 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def applyAndDelay(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #239 (line in Coconut source)
    """
    applyAndDelay :: MonadIO m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- applyPolicy, and waits for as long as it says
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of((bind))(applyPolicy(policy, status), _coconut_partial(maybe, pure(nothing), _wait))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAndDelay)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _wait(status: RetryStatus) -> T.Any:  #247 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(liftIO(threadDelay(fromMaybe(0, status.rsPreviousDelay))), pure(Just(status)))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #247 (line in Coconut source)


@deriving(Read)  #251 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RetryAction'))  #252 (line in Coconut source)
class _coconut_union_RetryAction(_coconut.union_base):  #252 (line in Coconut source)
    """
    data RetryAction = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay Int
    -- what to do about a failure: the policy always has the last word on when
    --  to stop, but its delay can be replaced
    """  #257 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    if TYPE_CHECKING:  #252 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DontRetry], _coconut.typing.Type[ConsultPolicy], _coconut.typing.Type[ConsultPolicyOverrideDelay]], ...]]'  #252 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RetryAction]]'  #252 (line in Coconut source)
    else:  #252 (line in Coconut source)
        _coconut_union_variants = ('DontRetry', 'ConsultPolicy', 'ConsultPolicyOverrideDelay')  #252 (line in Coconut source)
class DontRetry(_coconut_union_RetryAction, _coconut.collections.namedtuple("DontRetry", ()), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ()  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)

class ConsultPolicy(_coconut_union_RetryAction, _coconut.collections.namedtuple("ConsultPolicy", ()), _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ()  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)

class ConsultPolicyOverrideDelay(_coconut_union_RetryAction, _coconut.NamedTuple("ConsultPolicyOverrideDelay", [("delay", 'int')]), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('delay',)  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        delay: int  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay,) = _coconut.data_field_getters(1)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay',))  #260 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    RetryAction: _coconut.typing.TypeAlias = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    _coconut_union_RetryAction.__union_variants__ = (DontRetry, ConsultPolicy, ConsultPolicyOverrideDelay)  #252 (line in Coconut source)
    _coconut_union_RetryAction.__union__ = _coconut_union_RetryAction  #252 (line in Coconut source)
    RetryAction = _coconut_union_RetryAction  #252 (line in Coconut source)

def toRetryAction(retry: bool) -> RetryAction:  #263 (line in Coconut source)
    """
    toRetryAction :: Bool -> RetryAction
    """  #266 (line in Coconut source)
    return ConsultPolicy() if retry else DontRetry()  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRetryAction)  #263 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def _go_on(policy: RetryPolicyM, status: RetryStatus, give_up: T.Any, again: _coconut.typing.Callable[[RetryStatus], T.Any], action: RetryAction) -> T.Any:  #270 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #270 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #270 (line in Coconut source)
            if _coconut.isinstance(action, DontRetry) or _coconut.isinstance(action, ConsultPolicy) or _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #270 (line in Coconut source)
                pass  #270 (line in Coconut source)
            else:  #270 (line in Coconut source)
                _coconut.match_must_be_total(action)  #270 (line in Coconut source)
        if _coconut.isinstance(action, DontRetry):  #279 (line in Coconut source)
            return give_up  #279 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicy):  #280 (line in Coconut source)
            return ((bind)(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again)))  #281 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #283 (line in Coconut source)
            delay = action.delay  #283 (line in Coconut source)
            return _go_on(  #284 (line in Coconut source)
                _changed(lambda _, _old: Just(delay), policy),  #285 (line in Coconut source)
                status,  #286 (line in Coconut source)
                give_up,  #287 (line in Coconut source)
                again,  #288 (line in Coconut source)
                ConsultPolicy())  #289 (line in Coconut source)


        # By the result:


        raise _coconut.NotImplementedError  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('5 policy, status, give_up, again, action', {"policy": 'RetryPolicyM', "status": 'RetryStatus', "give_up": 'T.Any', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "action": 'RetryAction', "return": 'T.Any'})  #270 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #270 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        if not _coconut_match_check_1:  #279 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("give_up" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #279 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, DontRetry):  #279 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, DontRetry, 'DontRetry', 0)  #279 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #279 (line in Coconut source)

                return give_up  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #280 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #280 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #280 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ConsultPolicy):  #280 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, ConsultPolicy, 'ConsultPolicy', 0)  #280 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #280 (line in Coconut source)
                status = _coconut_match_set_name_status  #280 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #280 (line in Coconut source)
                again = _coconut_match_set_name_again  #280 (line in Coconut source)

                return _coconut_tail_call_of((bind))(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again))  #281 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #283 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #283 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #283 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #283 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4]  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ConsultPolicyOverrideDelay):  #283 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, ConsultPolicyOverrideDelay, 'ConsultPolicyOverrideDelay', 1)  #283 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_10[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #283 (line in Coconut source)
                status = _coconut_match_set_name_status  #283 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #283 (line in Coconut source)
                again = _coconut_match_set_name_again  #283 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #283 (line in Coconut source)

                return _coconut_tail_call_of(_go_on)(  #284 (line in Coconut source)
                    _changed(lambda _, _old: Just(delay), policy),  #285 (line in Coconut source)
                    status,  #286 (line in Coconut source)
                    give_up,  #287 (line in Coconut source)
                    again,  #288 (line in Coconut source)
                    ConsultPolicy())  #289 (line in Coconut source)






        if _coconut_match_check_1 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




@_coconut_tco  #296 (line in Coconut source)
def resumeRetryingDynamic(  #296 (line in Coconut source)
    status: RetryStatus,  #297 (line in Coconut source)
    policy: RetryPolicyM,  #298 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #299 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #300 (line in Coconut source)
    ) -> T.Any:  #301 (line in Coconut source)
    """
    resumeRetryingDynamic :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action(status)  #305 (line in Coconut source)
        , (lambda result: (bind)(check(status, result), _coconut_partial(_go_on,  #306 (line in Coconut source)
            policy,  #307 (line in Coconut source)
            status,  #308 (line in Coconut source)
            pure(result),  #309 (line in Coconut source)
            _coconut_complex_partial(resumeRetryingDynamic, {1: policy, 2: check, 3: action}, 4, ())))))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetryingDynamic)  #296 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def resumeRetrying(  #315 (line in Coconut source)
    status: RetryStatus,  #316 (line in Coconut source)
    policy: RetryPolicyM,  #317 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #318 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #319 (line in Coconut source)
    ) -> T.Any:  #320 (line in Coconut source)
    """
    resumeRetrying :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
    -- retrying, starting from a given status
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(resumeRetryingDynamic)(status, policy, _coconut_base_compose(check, (_coconut_partial(fmap, toRetryAction), 0, False)), action)  #325 (line in Coconut source)


#: retrying :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
#: -- runs an action again for as long as the check on its result says to and
#: --  the policy allows, and gives the last result
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetrying)  #315 (line in Coconut source)


retrying = _coconut_partial(resumeRetrying, defaultRetryStatus)  #331 (line in Coconut source)

#: retryingDynamic :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
#: -- retrying, where the check can also say how long to wait
retryingDynamic = _coconut_partial(resumeRetryingDynamic, defaultRetryStatus)  #335 (line in Coconut source)


# By exceptions:


if TYPE_CHECKING:  #341 (line in Coconut source)
    _Handlers = _coconut.TypeAliasType("_Handlers", '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]')  # type: _coconut.typing.TypeAlias  #341 (line in Coconut source)
else:  #341 (line in Coconut source)
    _Handlers = _coconut_type_alias('_Handlers', '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]', _coconut.globals())  #341 (line in Coconut source)



@_coconut_tco  #344 (line in Coconut source)
def _asked(handlers: _Handlers, status: RetryStatus, exc: BaseException) -> T.Any:  #344 (line in Coconut source)
    """What the first handler that catches exc says to do about it."""  #345 (line in Coconut source)
    return _coconut_tail_call_of(next((  #346 (line in Coconut source)
            h.handler  #348 (line in Coconut source)
            for h in (handler(status) for handler in handlers)  #349 (line in Coconut source)
            if (isinstance)(exc, _handled_type(h.handler))),  #350 (line in Coconut source)
        const(throwM(exc)))  #352 (line in Coconut source)
        )(exc)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #344 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def resumeRecoveringDynamic(  #356 (line in Coconut source)
    status: RetryStatus,  #357 (line in Coconut source)
    policy: RetryPolicyM,  #358 (line in Coconut source)
    handlers: _Handlers,  #359 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #360 (line in Coconut source)
    ) -> T.Any:  #361 (line in Coconut source)
    """
    resumeRecoveringDynamic :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
    """  #364 (line in Coconut source)
    _coconut_where_known_0 = tuple(handlers)  #366 (line in Coconut source)

    @_coconut_tco  #368 (line in Coconut source)
    def _coconut_where_go_0(restore: T.Any, current: RetryStatus) -> T.Any:  #368 (line in Coconut source)
        return _coconut_tail_call_of((bind))(try_(restore(action(current)), BaseException), _coconut_partial(_recovered,  #369 (line in Coconut source)
            policy, _coconut_where_known_0, current, _coconut_partial(_coconut_where_go_0, restore)))  #370 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T, "RetryStatus": lambda: RetryStatus})  #368 (line in Coconut source)


    return _coconut_tail_call_of(mask)(lambda restore: _coconut_where_go_0(restore, status))  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoveringDynamic)  #356 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _recovered(policy: RetryPolicyM, handlers: _Handlers, status: RetryStatus, again: _coconut.typing.Callable[[RetryStatus], T.Any], result: Either[BaseException, T.Any]) -> T.Any:  #374 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #374 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #374 (line in Coconut source)
                pass  #374 (line in Coconut source)
            else:  #374 (line in Coconut source)
                _coconut.match_must_be_total(result)  #374 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #382 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #382 (line in Coconut source)
            return pure(x)  #382 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #383 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #383 (line in Coconut source)
            return (bind)(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #384 (line in Coconut source)


        raise _coconut.NotImplementedError  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('5 policy, handlers, status, again, result', {"policy": 'RetryPolicyM', "handlers": '_Handlers', "status": 'RetryStatus', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "result": 'Either[BaseException, T.Any]', "return": 'T.Any'})  #374 (line in Coconut source)
    def _recovered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not _coconut_match_check_2:  #382 (line in Coconut source)
            if _coconut_match_args_len == 5:  #382 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[4]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right):  #382 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_2 = True  #382 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #382 (line in Coconut source)
                        _coconut_match_check_2 = None  #382 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Right, 'Right', 1, ())  #382 (line in Coconut source)
            if _coconut_match_check_2:  #382 (line in Coconut source)
                x = _coconut_match_set_name_x  #382 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #382 (line in Coconut source)

        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("handlers" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #383 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #383 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_match_args[1]  #383 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[2]  #383 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #383 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left):  #383 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_14[0]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_2 = True  #383 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #383 (line in Coconut source)
                        _coconut_match_check_2 = None  #383 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #383 (line in Coconut source)
            if _coconut_match_check_2:  #383 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #383 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #383 (line in Coconut source)
                status = _coconut_match_set_name_status  #383 (line in Coconut source)
                again = _coconut_match_set_name_again  #383 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #383 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #384 (line in Coconut source)



        if not _coconut_match_check_2:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recovered', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #374 (line in Coconut source)




def _with_actions(handlers: _Handlers) -> _Handlers:  #387 (line in Coconut source)
    """Handlers that return RetryActions, from ones that return bools."""  #388 (line in Coconut source)
    return [_coconut_partial(_with_action, handler) for handler in handlers]  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_actions)  #387 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _with_action(  #392 (line in Coconut source)
    handler: _coconut.typing.Callable[[RetryStatus], Handler[T.Any]],  #393 (line in Coconut source)
    status: RetryStatus  #394 (line in Coconut source)
    ) -> Handler[T.Any]:  #395 (line in Coconut source)
    func = handler(status).handler  #396 (line in Coconut source)
    exc_type: T.Any = _handled_type(func)  #397 (line in Coconut source)
    @_coconut_tco  # type: ignore  #398 (line in Coconut source)
    def _coconut_lambda_2(exc: exc_type):  # type: ignore  #398 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(toRetryAction, func(exc))  # type: ignore  #398 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #398 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_2)  # type: ignore  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_action)  #392 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def resumeRecovering(  #401 (line in Coconut source)
    status: RetryStatus,  #402 (line in Coconut source)
    policy: RetryPolicyM,  #403 (line in Coconut source)
    handlers: _Handlers,  #404 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #405 (line in Coconut source)
    ) -> T.Any:  #406 (line in Coconut source)
    """
    resumeRecovering :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
    -- recovering, starting from a given status
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecoveringDynamic)(status, policy, _with_actions(handlers), action)  #411 (line in Coconut source)


#: recovering :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
#: -- runs an action again when it throws an exception for which the first
#: --  handler that catches it returns True, for as long as the policy allows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecovering)  #401 (line in Coconut source)


recovering = _coconut_partial(resumeRecovering, defaultRetryStatus)  #417 (line in Coconut source)

#: recoveringDynamic :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
#: -- recovering, where the handlers can also say how long to wait
recoveringDynamic = _coconut_partial(resumeRecoveringDynamic, defaultRetryStatus)  #421 (line in Coconut source)

#: skipAsyncExceptions :: MonadIO m => [RetryStatus -> Handler m Bool]
#: -- handlers to put before others, that never retry after an exception that
#: --  another thread threw
def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #426 (line in Coconut source)
    if TYPE_CHECKING:  #426 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #426 (line in Coconut source)
    else:  #426 (line in Coconut source)
        try: _ = _coconut_lambda_locals_1['_'] if '_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #426 (line in Coconut source)
        except _coconut.NameError: pass  #426 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    def _coconut_lambda_3(_: AsyncException):  #427 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #427 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #426 (line in Coconut source)




    return _coconut_lambda_3  #426 (line in Coconut source)

def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #426 (line in Coconut source)
    if TYPE_CHECKING:  #426 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #426 (line in Coconut source)
    else:  #426 (line in Coconut source)
        try: _ = _coconut_lambda_locals_2['_'] if '_' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #426 (line in Coconut source)
        except _coconut.NameError: pass  #426 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    def _coconut_lambda_4(_: SomeAsyncException):  #428 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #428 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #426 (line in Coconut source)




    return _coconut_lambda_4  #426 (line in Coconut source)

skipAsyncExceptions: T.List[_coconut.typing.Callable[[RetryStatus], Handler[T.Any]]] = [  #426 (line in Coconut source)
    lambda _: Handler(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),  #427 (line in Coconut source)
    lambda _: Handler(_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))]  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def resumeRecoverAll(  #432 (line in Coconut source)
    status: RetryStatus,  #433 (line in Coconut source)
    policy: RetryPolicyM,  #434 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #435 (line in Coconut source)
    ) -> T.Any:  #436 (line in Coconut source)
    """
    resumeRecoverAll :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> (RetryStatus -> m a) -> m a
    """  #439 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #443 (line in Coconut source)
        else:  #440 (line in Coconut source)
            try: _ = _coconut_lambda_locals_3['_'] if '_' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #440 (line in Coconut source)
            except _coconut.NameError: pass  #440 (line in Coconut source)
        @_coconut_tco  #440 (line in Coconut source)
        def _coconut_lambda_5(_: Exception):  #443 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #443 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #440 (line in Coconut source)
            lambda: {"Exception": lambda: Exception})  #443 (line in Coconut source)




        return _coconut_lambda_5  #440 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecovering)(  #440 (line in Coconut source)
        status,  #441 (line in Coconut source)
        policy,  #442 (line in Coconut source)
        [*skipAsyncExceptions, lambda _: Handler(_coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))],  #443 (line in Coconut source)
        action)  #444 (line in Coconut source)


#: recoverAll :: (MonadIO m, MonadMask m) => RetryPolicyM m -> (RetryStatus -> m a) -> m a
#: -- recovering, from any exception but the asynchronous ones
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoverAll)  #432 (line in Coconut source)


recoverAll = _coconut_partial(resumeRecoverAll, defaultRetryStatus)  #450 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def stepping(  #453 (line in Coconut source)
    policy: RetryPolicyM,  #454 (line in Coconut source)
    handlers: _Handlers,  #455 (line in Coconut source)
    schedule: _coconut.typing.Callable[[RetryStatus], T.Any],  #456 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any],  #457 (line in Coconut source)
    status: RetryStatus  #458 (line in Coconut source)
    ) -> T.Any:  #459 (line in Coconut source)
    """
    stepping :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m ()) -> (RetryStatus -> m a) -> RetryStatus -> m (Maybe a)
    -- recovering, one try at a time: if there should be another, gives the
    --  status for it to schedule, and returns Nothing
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(action(status), BaseException), _coconut_lambda_partial(either,  #465 (line in Coconut source)
        lambda exc: (bind)(_asked(handlers, status, exc),  #466 (line in Coconut source)
            (lambda retry: (bind)(applyPolicy(policy, status), _coconut_lambda_partial(maybe,  #467 (line in Coconut source)
                throwM(exc), lambda later: (seqM)(schedule(later), pure(nothing))))  #468 (line in Coconut source)
            if retry else throwM(exc))),  #469 (line in Coconut source)
        _coconut_base_compose(Just, (pure, 0, False))))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepping)  #453 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def retryOnError(  #475 (line in Coconut source)
    policy: RetryPolicyM,  #476 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #477 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #478 (line in Coconut source)
    ) -> T.Any:  #479 (line in Coconut source)
    """
    retryOnError :: (MonadIO m, MonadError e m) => RetryPolicyM m -> (RetryStatus -> e -> m Bool) -> (RetryStatus -> m a) -> m a
    -- for the errors of a MonadError, such as an ExceptT's
    """  #483 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    def _coconut_where_go_1(status: RetryStatus) -> T.Any:  #485 (line in Coconut source)
        if TYPE_CHECKING:  #486 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_go_on(  #491 (line in Coconut source)
                        policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for  #492 (line in Coconut source)
                    [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #491 (line in Coconut source)
        else:  #486 (line in Coconut source)
            @_coconut_tco  #486 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #486 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #486 (line in Coconut source)
                if TYPE_CHECKING:  #486 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut_sentinel  #486 (line in Coconut source)
                    _coconut_match_set_name_retry_it = _coconut_sentinel  #486 (line in Coconut source)
                    failure = _coconut_sentinel  #486 (line in Coconut source)
                    retry_it = _coconut_sentinel  #486 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #486 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #486 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #486 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #486 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #486 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #486 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_15[0]  #486 (line in Coconut source)
                _coconut_match_set_name_retry_it = _coconut_match_temp_15[1]  #486 (line in Coconut source)
                if _coconut_match_kwargs:  #486 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #486 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #486 (line in Coconut source)
                retry_it = _coconut_match_set_name_retry_it  #486 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #486 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((failure, retry_it))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #486 (line in Coconut source)
                return _coconut_tail_call_of(_go_on)(  #491 (line in Coconut source)
                            policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))  #492 (line in Coconut source)

        return _coconut_tail_call_of((bind))(  #489 (line in Coconut source)
            catchError(  #486 (line in Coconut source)
            (fmap)(Right, action(status))  #487 (line in Coconut source)
            , lambda err: (fmap)(lambda retry: Left((err, retry)), check(status, err))),  #488 (line in Coconut source)
            _coconut_lambda_partial(either,  #489 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_go_on(  #491 (line in Coconut source)
                    policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for  #492 (line in Coconut source)
                [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #491 (line in Coconut source)
            pure))  #495 (line in Coconut source)


    # Reports:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"RetryStatus": lambda: RetryStatus, "T": lambda: T})  #485 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_1)(defaultRetryStatus)  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnError)  #475 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def logRetries(  #502 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], T.Any],  #503 (line in Coconut source)
    reporter: _coconut.typing.Callable[[bool, T.Any, RetryStatus], T.Any],  #504 (line in Coconut source)
    status: RetryStatus  #505 (line in Coconut source)
    ) -> Handler[T.Any]:  #506 (line in Coconut source)
    """
    logRetries :: (Monad m, Exception e) => (e -> m Bool) -> (Bool -> e -> RetryStatus -> m ()) -> RetryStatus -> Handler m Bool
    -- a handler that reports the exceptions of the type that test's parameter
    --  is annotated with, and whether they're retried:
    --  recovering(policy, [logRetries$(test, (b, e, s) => putStrLn(defaultLogMsg(b, e, s)))], action)
    """  #512 (line in Coconut source)
    exc_type: T.Any = _handled_type(test)  #513 (line in Coconut source)
    @_coconut_tco  # type: ignore  #514 (line in Coconut source)
    def _coconut_lambda_7(exc: exc_type):  # type: ignore  #514 (line in Coconut source)
        return _coconut_tail_call_of((bind))(test(exc), (lambda retry: (seqM)(reporter(retry, exc, status), pure(retry))))  # type: ignore  #514 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #514 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_7)  # type: ignore  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logRetries)  #502 (line in Coconut source)


def defaultLogMsg(retry: bool, exc: BaseException, status: RetryStatus) -> str:  #517 (line in Coconut source)
    """
    defaultLogMsg :: Exception e => Bool -> e -> RetryStatus -> String
    """  #520 (line in Coconut source)
    return f"[retry:{status.rsIterNumber}] Encountered {exc}. {'Retrying.' if retry else 'Crashing.'}"  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogMsg)  #517 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def simulatePolicy(n: int, policy: RetryPolicyM) -> T.Any:  #524 (line in Coconut source)
    """
    simulatePolicy :: Monad m => Int -> RetryPolicyM m -> m [(Int, Maybe Int)]
    -- what the policy says to the first n tries, without waiting
    """  #528 (line in Coconut source)
    if TYPE_CHECKING:  #529 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #530 (line in Coconut source)
    else:  #529 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #529 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_match_set_name_delays = _coconut_sentinel  #529 (line in Coconut source)
                delays = _coconut_sentinel  #529 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #530 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #529 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #529 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #529 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #529 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #529 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #529 (line in Coconut source)
            _coconut_match_set_name_delays = _coconut_match_temp_16[1]  #529 (line in Coconut source)
            if _coconut_match_kwargs:  #529 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #529 (line in Coconut source)
            delays = _coconut_match_set_name_delays  #529 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #529 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, delays))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #529 (line in Coconut source)
            return list(delays)  #530 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #529 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8),  #530 (line in Coconut source)
        foldM(_coconut_partial(_simulated, policy), (defaultRetryStatus, ()), range(n + 1)))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicy)  #524 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def _simulated(  #534 (line in Coconut source)
    policy: RetryPolicyM,  #535 (line in Coconut source)
    so_far: (_coconut.typing.Tuple[RetryStatus, T.Tuple[T.Any, ...]]),  #536 (line in Coconut source)
    i: int  #537 (line in Coconut source)
    ) -> T.Any:  #538 (line in Coconut source)
    _coconut_where_status_0, _coconut_where_delays_0 = so_far  #545 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda delay: (  #539 (line in Coconut source)
        RetryStatus(  #540 (line in Coconut source)
            i + 1, min(_coconut_where_status_0.rsCumulativeDelay + fromMaybe(0, delay), _LONGEST), delay),  #541 (line in Coconut source)
        (*_coconut_where_delays_0, (i, delay))),  #543 (line in Coconut source)
        policy.getRetryPolicyM(_coconut_where_status_0))  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simulated)  #534 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def simulatePolicyPP(n: int, policy: RetryPolicyM) -> IO[Unit]:  #548 (line in Coconut source)
    """
    simulatePolicyPP :: Int -> RetryPolicyM IO -> IO ()
    -- prints what simulatePolicy gives
    """  #552 (line in Coconut source)
    return _coconut_tail_call_of((bind))(((bind)(simulatePolicy(n, policy), _report)), IO.__pure__)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicyPP)  #548 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def _report(delays: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Maybe[int]])]) -> IO[Unit]:  #556 (line in Coconut source)
    if TYPE_CHECKING:  #557 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #557 (line in Coconut source)
    else:  #557 (line in Coconut source)
        @_coconut_tco  #557 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #557 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #557 (line in Coconut source)
                _coconut_match_set_name_delay = _coconut_sentinel  #557 (line in Coconut source)
                i = _coconut_sentinel  #557 (line in Coconut source)
                delay = _coconut_sentinel  #557 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #557 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #557 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #557 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #557 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #557 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #557 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #557 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_17[0]  #557 (line in Coconut source)
            _coconut_match_set_name_delay = _coconut_match_temp_17[1]  #557 (line in Coconut source)
            if _coconut_match_kwargs:  #557 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #557 (line in Coconut source)
            i = _coconut_match_set_name_i  #557 (line in Coconut source)
            delay = _coconut_match_set_name_delay  #557 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #557 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, delay))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #557 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")  #557 (line in Coconut source)

    return _coconut_tail_call_of((seqM))(mapM_((((lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)), delays), putStrLn(  #557 (line in Coconut source)
        "Total cumulative delay would be: "  #558 (line in Coconut source)
        + _milliseconds(min(sum((fromMaybe(0, delay) for _, delay in delays)), _LONGEST))))  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #556 (line in Coconut source)


def _milliseconds(delay: int) -> str:  #563 (line in Coconut source)
    return (f"{delay}us" if delay < 1000 else f"{delay / 1000}ms")  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_milliseconds)  #563 (line in Coconut source)


__all__ = [  #568 (line in Coconut source)
    "DontRetry",  #569 (line in Coconut source)
    "ConsultPolicy",  #570 (line in Coconut source)
    "ConsultPolicyOverrideDelay",  #571 (line in Coconut source)
    "Handler",  #572 (line in Coconut source)
    "RetryStatus",  #573 (line in Coconut source)
    "defaultRetryStatus",  #574 (line in Coconut source)
    "rsIterNumber",  #575 (line in Coconut source)
    "rsCumulativeDelay",  #576 (line in Coconut source)
    "rsPreviousDelay",  #577 (line in Coconut source)
    "rsIterNumberL",  #578 (line in Coconut source)
    "rsCumulativeDelayL",  #579 (line in Coconut source)
    "rsPreviousDelayL",  #580 (line in Coconut source)
    "RetryPolicyM",  #581 (line in Coconut source)
    "RetryPolicy",  #582 (line in Coconut source)
    "retryPolicy",  #583 (line in Coconut source)
    "limitRetries",  #584 (line in Coconut source)
    "constantDelay",  #585 (line in Coconut source)
    "exponentialBackoff",  #586 (line in Coconut source)
    "fullJitterBackoff",  #587 (line in Coconut source)
    "fibonacciBackoff",  #588 (line in Coconut source)
    "retryPolicyDefault",  #589 (line in Coconut source)
    "natTransformRetryPolicy",  #590 (line in Coconut source)
    "limitRetriesByDelay",  #591 (line in Coconut source)
    "limitRetriesByCumulativeDelay",  #592 (line in Coconut source)
    "capDelay",  #593 (line in Coconut source)
    "applyPolicy",  #594 (line in Coconut source)
    "applyAndDelay",  #595 (line in Coconut source)
    "RetryAction",  #596 (line in Coconut source)
    "toRetryAction",  #597 (line in Coconut source)
    "resumeRetryingDynamic",  #598 (line in Coconut source)
    "resumeRetrying",  #599 (line in Coconut source)
    "retrying",  #600 (line in Coconut source)
    "retryingDynamic",  #601 (line in Coconut source)
    "resumeRecoveringDynamic",  #602 (line in Coconut source)
    "resumeRecovering",  #603 (line in Coconut source)
    "recovering",  #604 (line in Coconut source)
    "recoveringDynamic",  #605 (line in Coconut source)
    "skipAsyncExceptions",  #606 (line in Coconut source)
    "resumeRecoverAll",  #607 (line in Coconut source)
    "recoverAll",  #608 (line in Coconut source)
    "stepping",  #609 (line in Coconut source)
    "retryOnError",  #610 (line in Coconut source)
    "logRetries",  #611 (line in Coconut source)
    "defaultLogMsg",  #612 (line in Coconut source)
    "simulatePolicy",  #613 (line in Coconut source)
    "simulatePolicyPP"]  #614 (line in Coconut source)
