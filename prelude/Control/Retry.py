#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x51e072be

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.Control.Exception import _calling  #33 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #33 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #40 (line in Coconut source)
from prelude.Control.Monad import foldM  #41 (line in Coconut source)
from prelude.Control.Monad import mapM_  #41 (line in Coconut source)
from prelude.Control.Monad.Catch import mask  #42 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #42 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #42 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #43 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #43 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #44 (line in Coconut source)
from prelude.System.Random import randomRIO  #45 (line in Coconut source)


@deriving(Read)  #48 (line in Coconut source)
class RetryStatus(_coconut.NamedTuple("RetryStatus", [("rsIterNumber", 'int'), ("rsCumulativeDelay", 'int'), ("rsPreviousDelay", 'Maybe[int]')])):  #49 (line in Coconut source)
    """
    data RetryStatus = RetryStatus
      { rsIterNumber :: Int, rsCumulativeDelay :: Int, rsPreviousDelay :: Maybe Int }
    -- how many retries there have been, and how long they waited
    """  #54 (line in Coconut source)


    #: defaultRetryStatus :: RetryStatus
    #: -- the status of the first try
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('rsIterNumber', 'rsCumulativeDelay', 'rsPreviousDelay')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        rsIterNumber: int  #49 (line in Coconut source)
        rsCumulativeDelay: int  #49 (line in Coconut source)
        rsPreviousDelay: Maybe[int]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsIterNumber, rsCumulativeDelay, rsPreviousDelay,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsIterNumber', 'rsCumulativeDelay', 'rsPreviousDelay'))  #49 (line in Coconut source)

defaultRetryStatus = RetryStatus(0, 0, nothing)  #59 (line in Coconut source)

rsIterNumber = ((lambda _coconut_obj: _coconut_obj.rsIterNumber) if TYPE_CHECKING else _coconut.operator.attrgetter("rsIterNumber"))  #61 (line in Coconut source)
rsCumulativeDelay = ((lambda _coconut_obj: _coconut_obj.rsCumulativeDelay) if TYPE_CHECKING else _coconut.operator.attrgetter("rsCumulativeDelay"))  #62 (line in Coconut source)
rsPreviousDelay = ((lambda _coconut_obj: _coconut_obj.rsPreviousDelay) if TYPE_CHECKING else _coconut.operator.attrgetter("rsPreviousDelay"))  #63 (line in Coconut source)

#: rsIterNumberL :: Lens' RetryStatus Int
rsIterNumberL = lens(rsIterNumber, lambda rs, n: rs._replace(rsIterNumber=n))  #66 (line in Coconut source)
#: rsCumulativeDelayL :: Lens' RetryStatus Int
rsCumulativeDelayL = lens(rsCumulativeDelay, lambda rs, n: rs._replace(rsCumulativeDelay=n))  #68 (line in Coconut source)
#: rsPreviousDelayL :: Lens' RetryStatus (Maybe Int)
rsPreviousDelayL = lens(rsPreviousDelay, lambda rs, n: rs._replace(rsPreviousDelay=n))  #70 (line in Coconut source)


class RetryPolicyM(_coconut.NamedTuple("RetryPolicyM", [("getRetryPolicyM", '_coconut.typing.Callable[[RetryStatus], T.Any]')])):  #73 (line in Coconut source)
    """
    newtype RetryPolicyM m = RetryPolicyM { getRetryPolicyM :: RetryStatus -> m (Maybe Int) }
    -- how long to wait before trying again, or Nothing to give up. With two
    --  together, (<>), either can give up, and the longer delay is used
    """  #78 (line in Coconut source)

    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('getRetryPolicyM',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        getRetryPolicyM: _coconut.typing.Callable[[RetryStatus], T.Any]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getRetryPolicyM,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

    def __mappend__(self, other: RetryPolicyM) -> RetryPolicyM:  #80 (line in Coconut source)
        return RetryPolicyM(  #80 (line in Coconut source)
            lambda status: (bind)(self.getRetryPolicyM(status),  #81 (line in Coconut source)
                (lambda a: pure(nothing) if a == nothing else fmap(  #82 (line in Coconut source)
                    _coconut_partial(_longer, a), other.getRetryPolicyM(status)))))  #83 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __mempty__() -> RetryPolicyM:  #89 (line in Coconut source)
        return _coconut_tail_call_of(constantDelay)(0)  #89 (line in Coconut source)


    def __repr__(self) -> str:  #91 (line in Coconut source)
        return "<RetryPolicyM>"  #91 (line in Coconut source)


    #: type RetryPolicy = forall m. Monad m => RetryPolicyM m

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getRetryPolicyM',))  #91 (line in Coconut source)

RetryPolicy = RetryPolicyM  #95 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _longer(a: Maybe[int], b: Maybe[int]) -> Maybe[int]:  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        if _coconut.isinstance(a, Just) and _coconut.isinstance(b, Just):  #100 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(a))[0]  #100 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Just)(b))[0]  #100 (line in Coconut source)
            return Just(max(x, y))  #100 (line in Coconut source)
        return nothing  #101 (line in Coconut source)


#: (as in Haskell, a delay doesn't grow past the largest Int)
else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('2 a, b', {"a": 'Maybe[int]', "b": 'Maybe[int]', "return": 'Maybe[int]'})  #98 (line in Coconut source)
    def _longer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #100 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #100 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #100 (line in Coconut source)
                        _coconut_match_check_0 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                y = _coconut_match_set_name_y  #100 (line in Coconut source)

                return _coconut_tail_call_of(Just)(max(x, y))  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 2:  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)

                return nothing  #101 (line in Coconut source)




        if not _coconut_match_check_0:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _longer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




_LONGEST = 2**63 - 1  #105 (line in Coconut source)


# Policies:


def retryPolicy(func: _coconut.typing.Callable[[RetryStatus], Maybe[int]]) -> RetryPolicyM:  #111 (line in Coconut source)
    """
    retryPolicy :: Monad m => (RetryStatus -> Maybe Int) -> RetryPolicyM m
    -- a policy that has no effects of its own
    """  #115 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(func, (pure, 0, False)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryPolicy)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def limitRetries(n: int) -> RetryPolicyM:  #119 (line in Coconut source)
    """
    limitRetries :: Int -> RetryPolicy
    -- retries at once, up to n times
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: nothing if status.rsIterNumber >= n else Just(0))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetries)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def constantDelay(delay: int) -> RetryPolicyM:  #127 (line in Coconut source)
    """
    constantDelay :: Monad m => Int -> RetryPolicyM m
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(const(Just(delay)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constantDelay)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def exponentialBackoff(base: int) -> RetryPolicyM:  #134 (line in Coconut source)
    """
    exponentialBackoff :: Monad m => Int -> RetryPolicyM m
    -- twice as long each time
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(lambda status: Just(_doubled(base, status.rsIterNumber)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialBackoff)  #134 (line in Coconut source)


def _doubled(base: int, n: int) -> int:  #142 (line in Coconut source)
    return min(base * 2**min(n, 64), _LONGEST)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doubled)  #142 (line in Coconut source)


def fullJitterBackoff(base: int) -> RetryPolicyM:  #145 (line in Coconut source)
    """
    fullJitterBackoff :: MonadIO m => Int -> RetryPolicyM m
    -- exponentialBackoff, with a random half of each delay, so that programs
    --  that failed together don't try again together
    """  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _coconut_lambda_0(status):  #152 (line in Coconut source)
        half = _doubled(base, status.rsIterNumber) // 2  #152 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda extra: Just(half + extra), liftIO(randomRIO((0, half))))  #153 (line in Coconut source)

    return RetryPolicyM(_coconut_lambda_0)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullJitterBackoff)  #145 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def fibonacciBackoff(base: int) -> RetryPolicyM:  #157 (line in Coconut source)
    """
    fibonacciBackoff :: Monad m => Int -> RetryPolicyM m
    -- each delay is the sum of the last two
    """  #161 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            status = _coconut.typing.cast(_coconut.typing.Any, None)  #162 (line in Coconut source)
        else:  #162 (line in Coconut source)
            try: status = _coconut_lambda_locals_0['status'] if 'status' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #162 (line in Coconut source)
            except _coconut.NameError: pass  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #165 (line in Coconut source)
        else:  #162 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #162 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
                if TYPE_CHECKING:  #162 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut.unmatched  #162 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut.unmatched  #162 (line in Coconut source)
                    a = _coconut.unmatched  #165 (line in Coconut source)
                    b = _coconut.unmatched  #165 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #162 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #162 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #162 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4[0]  #162 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4[1]  #162 (line in Coconut source)
                if _coconut_match_kwargs:  #162 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
                a = _coconut_match_set_name_a  #162 (line in Coconut source)
                b = _coconut_match_set_name_b  #162 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #162 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)
                return (b, min(a + b, _LONGEST))  #165 (line in Coconut source)

        return _coconut_lambda_1  #162 (line in Coconut source)
    return _coconut_tail_call_of(retryPolicy)(  #162 (line in Coconut source)
        lambda status: Just((  #163 (line in Coconut source)
            _coconut_iter_getitem(((iterate)(((lambda _coconut_lambda_arg_0: ([((b, min(a + b, _LONGEST))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: status, )))), (0, base))),  #165 (line in Coconut source)
            (status.rsIterNumber + 1)))[  #166 (line in Coconut source)
            0]))  #167 (line in Coconut source)


#: retryPolicyDefault :: Monad m => RetryPolicyM m
#: -- a constant 50ms delay, up to 5 times
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fibonacciBackoff)  #157 (line in Coconut source)


retryPolicyDefault = (mappend)(constantDelay(50000), limitRetries(5))  #174 (line in Coconut source)


def natTransformRetryPolicy(nat: _coconut.typing.Callable[[T.Any], T.Any], policy: RetryPolicyM) -> RetryPolicyM:  #177 (line in Coconut source)
    """
    natTransformRetryPolicy :: (forall a. m a -> n a) -> RetryPolicyM m -> RetryPolicyM n
    """  #180 (line in Coconut source)
    return RetryPolicyM(_coconut_base_compose(policy.getRetryPolicyM, (nat, 0, False)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natTransformRetryPolicy)  #177 (line in Coconut source)


def _changed(  #184 (line in Coconut source)
    change: _coconut.typing.Callable[[RetryStatus, int], Maybe[int]],  #185 (line in Coconut source)
    policy: RetryPolicyM  #186 (line in Coconut source)
    ) -> RetryPolicyM:  #187 (line in Coconut source)
    """A policy with each of its delays changed, or turned into giving up."""  #188 (line in Coconut source)
    return RetryPolicyM(  #189 (line in Coconut source)
        lambda status: (fmap)(  #190 (line in Coconut source)
            _coconut_partial(maybe, nothing, _coconut_partial(change, status)),  #191 (line in Coconut source)
        policy.getRetryPolicyM(  #190 (line in Coconut source)
            status)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #184 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def limitRetriesByDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #196 (line in Coconut source)
    """
    limitRetriesByDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once a single delay would be limit or longer
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: nothing if delay >= limit else Just(delay), policy)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByDelay)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def limitRetriesByCumulativeDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #204 (line in Coconut source)
    """
    limitRetriesByCumulativeDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- gives up once all of the delays would be longer than limit together
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(  #209 (line in Coconut source)
        lambda status, delay: nothing if status.rsCumulativeDelay + delay > limit else Just(  #210 (line in Coconut source)
            delay),  #211 (line in Coconut source)
        policy)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitRetriesByCumulativeDelay)  #204 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def capDelay(limit: int, policy: RetryPolicyM) -> RetryPolicyM:  #217 (line in Coconut source)
    """
    capDelay :: Monad m => Int -> RetryPolicyM m -> RetryPolicyM m
    -- keeps each delay down to limit
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(lambda _, delay: Just(min(limit, delay)), policy)  #222 (line in Coconut source)


# Applying them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capDelay)  #217 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def applyPolicy(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #228 (line in Coconut source)
    """
    applyPolicy :: Monad m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- the status of the next try, if there should be one
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_lambda_partial(fmap, lambda delay: RetryStatus(  #233 (line in Coconut source)
        status.rsIterNumber + 1,  #234 (line in Coconut source)
        min(status.rsCumulativeDelay + delay, _LONGEST),  #235 (line in Coconut source)
        Just(delay))),  #236 (line in Coconut source)
        policy.getRetryPolicyM(status))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPolicy)  #228 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def applyAndDelay(policy: RetryPolicyM, status: RetryStatus) -> T.Any:  #240 (line in Coconut source)
    """
    applyAndDelay :: MonadIO m => RetryPolicyM m -> RetryStatus -> m (Maybe RetryStatus)
    -- applyPolicy, and waits for as long as it says
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of((bind))(applyPolicy(policy, status), _coconut_partial(maybe, pure(nothing), _wait))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAndDelay)  #240 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _wait(status: RetryStatus) -> T.Any:  #248 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(liftIO(threadDelay(fromMaybe(0, status.rsPreviousDelay))), pure(Just(status)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #248 (line in Coconut source)


@deriving(Read)  #252 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RetryAction'))  #253 (line in Coconut source)
class _coconut_union_RetryAction(_coconut.union_base):  #253 (line in Coconut source)
    """
    data RetryAction = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay Int
    -- what to do about a failure: the policy always has the last word on when
    --  to stop, but its delay can be replaced
    """  #258 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DontRetry], _coconut.typing.Type[ConsultPolicy], _coconut.typing.Type[ConsultPolicyOverrideDelay]], ...]]'  #253 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RetryAction]]'  #253 (line in Coconut source)
    else:  #253 (line in Coconut source)
        _coconut_union_variants = ('DontRetry', 'ConsultPolicy', 'ConsultPolicyOverrideDelay')  #253 (line in Coconut source)
class DontRetry(_coconut_union_RetryAction, _coconut.collections.namedtuple("DontRetry", ()), _coconut.union_variant):  #259 (line in Coconut source)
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

class ConsultPolicy(_coconut_union_RetryAction, _coconut.collections.namedtuple("ConsultPolicy", ()), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ()  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)

class ConsultPolicyOverrideDelay(_coconut_union_RetryAction, _coconut.NamedTuple("ConsultPolicyOverrideDelay", [("delay", 'int')]), _coconut.union_variant):  #261 (line in Coconut source)
    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ('delay',)  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        delay: int  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (delay,) = _coconut.data_field_getters(1)  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('delay',))  #261 (line in Coconut source)


if TYPE_CHECKING:  #253 (line in Coconut source)
    RetryAction: _coconut.typing.TypeAlias = DontRetry | ConsultPolicy | ConsultPolicyOverrideDelay  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    _coconut_union_RetryAction.__union_variants__ = (DontRetry, ConsultPolicy, ConsultPolicyOverrideDelay)  #253 (line in Coconut source)
    _coconut_union_RetryAction.__union__ = _coconut_union_RetryAction  #253 (line in Coconut source)
    RetryAction = _coconut_union_RetryAction  #253 (line in Coconut source)

def toRetryAction(retry: bool) -> RetryAction:  #264 (line in Coconut source)
    """
    toRetryAction :: Bool -> RetryAction
    """  #267 (line in Coconut source)
    return ConsultPolicy() if retry else DontRetry()  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRetryAction)  #264 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def _go_on(policy: RetryPolicyM, status: RetryStatus, give_up: T.Any, again: _coconut.typing.Callable[[RetryStatus], T.Any], action: RetryAction) -> T.Any:  #271 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #271 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #271 (line in Coconut source)
            if _coconut.isinstance(action, DontRetry) or _coconut.isinstance(action, ConsultPolicy) or _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #271 (line in Coconut source)
                pass  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(action)  #271 (line in Coconut source)
        if _coconut.isinstance(action, DontRetry):  #280 (line in Coconut source)
            return give_up  #280 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicy):  #281 (line in Coconut source)
            return ((bind)(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again)))  #282 (line in Coconut source)
        if _coconut.isinstance(action, ConsultPolicyOverrideDelay):  #284 (line in Coconut source)
            delay = action.delay  #284 (line in Coconut source)
            return _go_on(  #285 (line in Coconut source)
                _changed(lambda _, _old: Just(delay), policy),  #286 (line in Coconut source)
                status,  #287 (line in Coconut source)
                give_up,  #288 (line in Coconut source)
                again,  #289 (line in Coconut source)
                ConsultPolicy())  #290 (line in Coconut source)


        # By the result:


        raise _coconut.NotImplementedError  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    @_coconut_match_params('5 policy, status, give_up, again, action', {"policy": 'RetryPolicyM', "status": 'RetryStatus', "give_up": 'T.Any', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "action": 'RetryAction', "return": 'T.Any'})  #271 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
        """Runs again(the next status) if the action and the policy say so, and otherwise give_up."""  #271 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #271 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
        if not _coconut_match_check_1:  #280 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("give_up" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #280 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, DontRetry):  #280 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, DontRetry, 'DontRetry', 0)  #280 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #280 (line in Coconut source)

                return give_up  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #281 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #281 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #281 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #281 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[4]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ConsultPolicy):  #281 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, ConsultPolicy, 'ConsultPolicy', 0)  #281 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #281 (line in Coconut source)
                status = _coconut_match_set_name_status  #281 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #281 (line in Coconut source)
                again = _coconut_match_set_name_again  #281 (line in Coconut source)

                return _coconut_tail_call_of((bind))(applyAndDelay(policy, status), _coconut_partial(maybe, give_up, again))  #282 (line in Coconut source)

        if not _coconut_match_check_1:  #284 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("give_up" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[1]  #284 (line in Coconut source)
                _coconut_match_set_name_give_up = _coconut_match_args[2]  #284 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #284 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ConsultPolicyOverrideDelay):  #284 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, ConsultPolicyOverrideDelay, 'ConsultPolicyOverrideDelay', 1)  #284 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_delay = _coconut_match_temp_10[0]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_match_check_1:  #284 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #284 (line in Coconut source)
                status = _coconut_match_set_name_status  #284 (line in Coconut source)
                give_up = _coconut_match_set_name_give_up  #284 (line in Coconut source)
                again = _coconut_match_set_name_again  #284 (line in Coconut source)
                delay = _coconut_match_set_name_delay  #284 (line in Coconut source)

                return _coconut_tail_call_of(_go_on)(  #285 (line in Coconut source)
                    _changed(lambda _, _old: Just(delay), policy),  #286 (line in Coconut source)
                    status,  #287 (line in Coconut source)
                    give_up,  #288 (line in Coconut source)
                    again,  #289 (line in Coconut source)
                    ConsultPolicy())  #290 (line in Coconut source)






        if _coconut_match_check_1 is False:  #271 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)




@_coconut_tco  #297 (line in Coconut source)
def resumeRetryingDynamic(  #297 (line in Coconut source)
    status: RetryStatus,  #298 (line in Coconut source)
    policy: RetryPolicyM,  #299 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #300 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #301 (line in Coconut source)
    ) -> T.Any:  #302 (line in Coconut source)
    """
    resumeRetryingDynamic :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action(status)  #306 (line in Coconut source)
        , (lambda result: (bind)(check(status, result), _coconut_partial(_go_on,  #307 (line in Coconut source)
            policy,  #308 (line in Coconut source)
            status,  #309 (line in Coconut source)
            pure(result),  #310 (line in Coconut source)
            _coconut_complex_partial(resumeRetryingDynamic, {1: policy, 2: check, 3: action}, 4, ())))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetryingDynamic)  #297 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def resumeRetrying(  #316 (line in Coconut source)
    status: RetryStatus,  #317 (line in Coconut source)
    policy: RetryPolicyM,  #318 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #319 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #320 (line in Coconut source)
    ) -> T.Any:  #321 (line in Coconut source)
    """
    resumeRetrying :: MonadIO m => RetryStatus -> RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
    -- retrying, starting from a given status
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(resumeRetryingDynamic)(status, policy, _coconut_base_compose(check, (_coconut_partial(fmap, toRetryAction), 0, False)), action)  #326 (line in Coconut source)


#: retrying :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m Bool) -> (RetryStatus -> m b) -> m b
#: -- runs an action again for as long as the check on its result says to and
#: --  the policy allows, and gives the last result
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRetrying)  #316 (line in Coconut source)


retrying = _coconut_partial(resumeRetrying, defaultRetryStatus)  #332 (line in Coconut source)

#: retryingDynamic :: MonadIO m => RetryPolicyM m -> (RetryStatus -> b -> m RetryAction) -> (RetryStatus -> m b) -> m b
#: -- retrying, where the check can also say how long to wait
retryingDynamic = _coconut_partial(resumeRetryingDynamic, defaultRetryStatus)  #336 (line in Coconut source)


# By exceptions:


if TYPE_CHECKING:  #342 (line in Coconut source)
    _Handlers = _coconut.TypeAliasType("_Handlers", '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]')  # type: _coconut.typing.TypeAlias  #342 (line in Coconut source)
else:  #342 (line in Coconut source)
    _Handlers = _coconut_type_alias('_Handlers', '_coconut.typing.Iterable[(_coconut.typing.Callable[[RetryStatus], Handler[T.Any]])]', _coconut.globals())  #342 (line in Coconut source)



@_coconut_tco  #345 (line in Coconut source)
def _asked(handlers: _Handlers, status: RetryStatus, exc: BaseException) -> T.Any:  #345 (line in Coconut source)
    """What the first handler that catches exc says to do about it."""  #346 (line in Coconut source)
    return _coconut_tail_call_of(next((  #347 (line in Coconut source)
            h.handler  #349 (line in Coconut source)
            for h in (handler(status) for handler in handlers)  #350 (line in Coconut source)
            if (isinstance)(exc, _handled_type(h.handler))),  #351 (line in Coconut source)
        const(throwM(exc)))  #353 (line in Coconut source)
        )(exc)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #345 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def resumeRecoveringDynamic(  #357 (line in Coconut source)
    status: RetryStatus,  #358 (line in Coconut source)
    policy: RetryPolicyM,  #359 (line in Coconut source)
    handlers: _Handlers,  #360 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #361 (line in Coconut source)
    ) -> T.Any:  #362 (line in Coconut source)
    """
    resumeRecoveringDynamic :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
    """  #365 (line in Coconut source)
    _coconut_where_known_0 = tuple(handlers)  #367 (line in Coconut source)

    @_coconut_tco  #369 (line in Coconut source)
    def _coconut_where_go_0(restore: T.Any, current: RetryStatus) -> T.Any:  #369 (line in Coconut source)
        return _coconut_tail_call_of((bind))(try_(restore(_calling(action, current, throw=throwM)), BaseException), _coconut_partial(_recovered,  #370 (line in Coconut source)
            policy, _coconut_where_known_0, current, _coconut_partial(_coconut_where_go_0, restore)))  #371 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T, "RetryStatus": lambda: RetryStatus})  #369 (line in Coconut source)


    return _coconut_tail_call_of(mask)(lambda restore: _coconut_where_go_0(restore, status))  #366 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoveringDynamic)  #357 (line in Coconut source)


if TYPE_CHECKING:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def _recovered(policy: RetryPolicyM, handlers: _Handlers, status: RetryStatus, again: _coconut.typing.Callable[[RetryStatus], T.Any], result: Either[BaseException, T.Any]) -> T.Any:  #375 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #375 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #375 (line in Coconut source)
                pass  #375 (line in Coconut source)
            else:  #375 (line in Coconut source)
                _coconut.match_must_be_total(result)  #375 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #383 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #383 (line in Coconut source)
            return pure(x)  #383 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #384 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #384 (line in Coconut source)
            return (bind)(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #385 (line in Coconut source)


        raise _coconut.NotImplementedError  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    @_coconut_match_params('5 policy, handlers, status, again, result', {"policy": 'RetryPolicyM', "handlers": '_Handlers', "status": 'RetryStatus', "again": '_coconut.typing.Callable[[RetryStatus], T.Any]', "result": 'Either[BaseException, T.Any]', "return": 'T.Any'})  #375 (line in Coconut source)
    def _recovered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if _coconut_match_args_len == 5:  #383 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[4]  #383 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #383 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #383 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #383 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_2 = True  #383 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #383 (line in Coconut source)
                        _coconut_match_check_2 = None  #383 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Right, 'Right', 1, ())  #383 (line in Coconut source)
            if _coconut_match_check_2:  #383 (line in Coconut source)
                x = _coconut_match_set_name_x  #383 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #383 (line in Coconut source)

        if not _coconut_match_check_2:  #384 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("policy" not in _coconut_match_kwargs) and ("handlers" not in _coconut_match_kwargs) and ("status" not in _coconut_match_kwargs) and ("again" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                _coconut_match_set_name_policy = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_set_name_handlers = _coconut_match_args[1]  #384 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_args[2]  #384 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[3]  #384 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[4]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #384 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #384 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_14[0]  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_2 = True  #384 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #384 (line in Coconut source)
                        _coconut_match_check_2 = None  #384 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #384 (line in Coconut source)
            if _coconut_match_check_2:  #384 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #384 (line in Coconut source)
                handlers = _coconut_match_set_name_handlers  #384 (line in Coconut source)
                status = _coconut_match_set_name_status  #384 (line in Coconut source)
                again = _coconut_match_set_name_again  #384 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #384 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_asked(handlers, status, exc), _coconut_partial(_go_on, policy, status, throwM(exc), again))  #385 (line in Coconut source)



        if not _coconut_match_check_2:  #375 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _recovered', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #375 (line in Coconut source)




def _with_actions(handlers: _Handlers) -> _Handlers:  #388 (line in Coconut source)
    """Handlers that return RetryActions, from ones that return bools."""  #389 (line in Coconut source)
    return [_coconut_partial(_with_action, handler) for handler in handlers]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_actions)  #388 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _with_action(  #393 (line in Coconut source)
    handler: _coconut.typing.Callable[[RetryStatus], Handler[T.Any]],  #394 (line in Coconut source)
    status: RetryStatus  #395 (line in Coconut source)
    ) -> Handler[T.Any]:  #396 (line in Coconut source)
    func = handler(status).handler  #397 (line in Coconut source)
    exc_type: T.Any = _handled_type(func)  #398 (line in Coconut source)
    @_coconut_tco  # type: ignore  #399 (line in Coconut source)
    def _coconut_lambda_2(exc: exc_type):  # type: ignore  #399 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(toRetryAction, func(exc))  # type: ignore  #399 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #399 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_2)  # type: ignore  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_action)  #393 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def resumeRecovering(  #402 (line in Coconut source)
    status: RetryStatus,  #403 (line in Coconut source)
    policy: RetryPolicyM,  #404 (line in Coconut source)
    handlers: _Handlers,  #405 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #406 (line in Coconut source)
    ) -> T.Any:  #407 (line in Coconut source)
    """
    resumeRecovering :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
    -- recovering, starting from a given status
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecoveringDynamic)(status, policy, _with_actions(handlers), action)  #412 (line in Coconut source)


#: recovering :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m a) -> m a
#: -- runs an action again when it throws an exception for which the first
#: --  handler that catches it returns True, for as long as the policy allows
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecovering)  #402 (line in Coconut source)


recovering = _coconut_partial(resumeRecovering, defaultRetryStatus)  #418 (line in Coconut source)

#: recoveringDynamic :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m RetryAction] -> (RetryStatus -> m a) -> m a
#: -- recovering, where the handlers can also say how long to wait
recoveringDynamic = _coconut_partial(resumeRecoveringDynamic, defaultRetryStatus)  #422 (line in Coconut source)

#: skipAsyncExceptions :: MonadIO m => [RetryStatus -> Handler m Bool]
#: -- handlers to put before others, that never retry after an exception that
#: --  another thread threw
def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #427 (line in Coconut source)
    else:  #427 (line in Coconut source)
        try: _ = _coconut_lambda_locals_1['_'] if '_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #427 (line in Coconut source)
        except _coconut.NameError: pass  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def _coconut_lambda_3(_: AsyncException):  #428 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #428 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3)  #427 (line in Coconut source)




    return _coconut_lambda_3  #427 (line in Coconut source)

def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _ = _coconut.typing.cast(_coconut.typing.Any, None)  #427 (line in Coconut source)
    else:  #427 (line in Coconut source)
        try: _ = _coconut_lambda_locals_2['_'] if '_' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #427 (line in Coconut source)
        except _coconut.NameError: pass  #427 (line in Coconut source)
    @_coconut_tco  #427 (line in Coconut source)
    def _coconut_lambda_4(_: SomeAsyncException):  #429 (line in Coconut source)
        return _coconut_tail_call_of(pure)(False)  #429 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #427 (line in Coconut source)




    return _coconut_lambda_4  #427 (line in Coconut source)

skipAsyncExceptions: T.List[_coconut.typing.Callable[[RetryStatus], Handler[T.Any]]] = [  #427 (line in Coconut source)
    lambda _: Handler(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, )))),  #428 (line in Coconut source)
    lambda _: Handler(_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))]  #429 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #427 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def resumeRecoverAll(  #433 (line in Coconut source)
    status: RetryStatus,  #434 (line in Coconut source)
    policy: RetryPolicyM,  #435 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #436 (line in Coconut source)
    ) -> T.Any:  #437 (line in Coconut source)
    """
    resumeRecoverAll :: (MonadIO m, MonadMask m) => RetryStatus -> RetryPolicyM m -> (RetryStatus -> m a) -> m a
    """  #440 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _ = _coconut.typing.cast(_coconut.typing.Any, None)  #444 (line in Coconut source)
        else:  #441 (line in Coconut source)
            try: _ = _coconut_lambda_locals_3['_'] if '_' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #441 (line in Coconut source)
            except _coconut.NameError: pass  #441 (line in Coconut source)
        @_coconut_tco  #441 (line in Coconut source)
        def _coconut_lambda_5(_: Exception):  #444 (line in Coconut source)
            return _coconut_tail_call_of(pure)(True)  #444 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #441 (line in Coconut source)
            lambda: {"Exception": lambda: Exception})  #444 (line in Coconut source)




        return _coconut_lambda_5  #441 (line in Coconut source)
    return _coconut_tail_call_of(resumeRecovering)(  #441 (line in Coconut source)
        status,  #442 (line in Coconut source)
        policy,  #443 (line in Coconut source)
        [*skipAsyncExceptions, lambda _: Handler(_coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, ))))],  #444 (line in Coconut source)
        action)  #445 (line in Coconut source)


#: recoverAll :: (MonadIO m, MonadMask m) => RetryPolicyM m -> (RetryStatus -> m a) -> m a
#: -- recovering, from any exception but the asynchronous ones
if not TYPE_CHECKING: _coconut_lazy_annotate_def(resumeRecoverAll)  #433 (line in Coconut source)


recoverAll = _coconut_partial(resumeRecoverAll, defaultRetryStatus)  #451 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def stepping(  #454 (line in Coconut source)
    policy: RetryPolicyM,  #455 (line in Coconut source)
    handlers: _Handlers,  #456 (line in Coconut source)
    schedule: _coconut.typing.Callable[[RetryStatus], T.Any],  #457 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any],  #458 (line in Coconut source)
    status: RetryStatus  #459 (line in Coconut source)
    ) -> T.Any:  #460 (line in Coconut source)
    """
    stepping :: (MonadIO m, MonadMask m) => RetryPolicyM m -> [RetryStatus -> Handler m Bool] -> (RetryStatus -> m ()) -> (RetryStatus -> m a) -> RetryStatus -> m (Maybe a)
    -- recovering, one try at a time: if there should be another, gives the
    --  status for it to schedule, and returns Nothing
    """  #465 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(action(status), BaseException), _coconut_lambda_partial(either,  #466 (line in Coconut source)
        lambda exc: (bind)(_asked(handlers, status, exc),  #467 (line in Coconut source)
            (lambda retry: (bind)(applyPolicy(policy, status), _coconut_lambda_partial(maybe,  #468 (line in Coconut source)
                throwM(exc), lambda later: (seqM)(schedule(later), pure(nothing))))  #469 (line in Coconut source)
            if retry else throwM(exc))),  #470 (line in Coconut source)
        _coconut_base_compose(Just, (pure, 0, False))))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepping)  #454 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def retryOnError(  #476 (line in Coconut source)
    policy: RetryPolicyM,  #477 (line in Coconut source)
    check: _coconut.typing.Callable[[RetryStatus, T.Any], T.Any],  #478 (line in Coconut source)
    action: _coconut.typing.Callable[[RetryStatus], T.Any]  #479 (line in Coconut source)
    ) -> T.Any:  #480 (line in Coconut source)
    """
    retryOnError :: (MonadIO m, MonadError e m) => RetryPolicyM m -> (RetryStatus -> e -> m Bool) -> (RetryStatus -> m a) -> m a
    -- for the errors of a MonadError, such as an ExceptT's
    """  #484 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def _coconut_where_go_1(status: RetryStatus) -> T.Any:  #486 (line in Coconut source)
        if TYPE_CHECKING:  #487 (line in Coconut source)
            _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_go_on(  #492 (line in Coconut source)
                        policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for  #493 (line in Coconut source)
                    [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #492 (line in Coconut source)
        else:  #487 (line in Coconut source)
            @_coconut_tco  #487 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #487 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)
                if TYPE_CHECKING:  #487 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut.unmatched  #487 (line in Coconut source)
                    _coconut_match_set_name_retry_it = _coconut.unmatched  #487 (line in Coconut source)
                    failure = _coconut.unmatched  #487 (line in Coconut source)
                    retry_it = _coconut.unmatched  #487 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #492 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #487 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #487 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #487 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_15[0]  #487 (line in Coconut source)
                _coconut_match_set_name_retry_it = _coconut_match_temp_15[1]  #487 (line in Coconut source)
                if _coconut_match_kwargs:  #487 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((failure, retry_it))', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #487 (line in Coconut source)
                retry_it = _coconut_match_set_name_retry_it  #487 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #487 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((failure, retry_it))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #487 (line in Coconut source)
                return _coconut_tail_call_of(_go_on)(  #492 (line in Coconut source)
                            policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))  #493 (line in Coconut source)

        return _coconut_tail_call_of((bind))(  #490 (line in Coconut source)
            catchError(  #487 (line in Coconut source)
            (fmap)(Right, action(status))  #488 (line in Coconut source)
            , lambda err: (fmap)(lambda retry: Left((err, retry)), check(status, err))),  #489 (line in Coconut source)
            _coconut_lambda_partial(either,  #490 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_go_on(  #492 (line in Coconut source)
                    policy, status, throwError(failure), _coconut_where_go_1, toRetryAction(retry_it))) for  #493 (line in Coconut source)
                [failure, retry_it] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #492 (line in Coconut source)
            pure))  #496 (line in Coconut source)


    # Reports:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"RetryStatus": lambda: RetryStatus, "T": lambda: T})  #486 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_1)(defaultRetryStatus)  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(retryOnError)  #476 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def logRetries(  #503 (line in Coconut source)
    test: _coconut.typing.Callable[[T.Any], T.Any],  #504 (line in Coconut source)
    reporter: _coconut.typing.Callable[[bool, T.Any, RetryStatus], T.Any],  #505 (line in Coconut source)
    status: RetryStatus  #506 (line in Coconut source)
    ) -> Handler[T.Any]:  #507 (line in Coconut source)
    """
    logRetries :: (Monad m, Exception e) => (e -> m Bool) -> (Bool -> e -> RetryStatus -> m ()) -> RetryStatus -> Handler m Bool
    -- a handler that reports the exceptions of the type that test's parameter
    --  is annotated with, and whether they're retried:
    --  recovering(policy, [logRetries$(test, (b, e, s) => putStrLn(defaultLogMsg(b, e, s)))], action)
    """  #513 (line in Coconut source)
    exc_type: T.Any = _handled_type(test)  #514 (line in Coconut source)
    @_coconut_tco  # type: ignore  #515 (line in Coconut source)
    def _coconut_lambda_7(exc: exc_type):  # type: ignore  #515 (line in Coconut source)
        return _coconut_tail_call_of((bind))(test(exc), (lambda retry: (seqM)(reporter(retry, exc, status), pure(retry))))  # type: ignore  #515 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"exc_type": lambda: exc_type})  # type: ignore  #515 (line in Coconut source)



    return _coconut_tail_call_of(Handler)(_coconut_lambda_7)  # type: ignore  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logRetries)  #503 (line in Coconut source)


def defaultLogMsg(retry: bool, exc: BaseException, status: RetryStatus) -> str:  #518 (line in Coconut source)
    """
    defaultLogMsg :: Exception e => Bool -> e -> RetryStatus -> String
    """  #521 (line in Coconut source)
    return f"[retry:{status.rsIterNumber}] Encountered {exc}. {'Retrying.' if retry else 'Crashing.'}"  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogMsg)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def simulatePolicy(n: int, policy: RetryPolicyM) -> T.Any:  #525 (line in Coconut source)
    """
    simulatePolicy :: Monad m => Int -> RetryPolicyM m -> m [(Int, Maybe Int)]
    -- what the policy says to the first n tries, without waiting
    """  #529 (line in Coconut source)
    if TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #531 (line in Coconut source)
    else:  #530 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #530 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_match_set_name_delays = _coconut.unmatched  #530 (line in Coconut source)
                delays = _coconut.unmatched  #531 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #530 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            _coconut_match_set_name_delays = _coconut_match_temp_16[1]  #530 (line in Coconut source)
            if _coconut_match_kwargs:  #530 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, delays))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
            delays = _coconut_match_set_name_delays  #530 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #530 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, delays))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)
            return list(delays)  #531 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #530 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(list(delays)) for [_coconut_wildcard, delays] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8),  #531 (line in Coconut source)
        foldM(_coconut_partial(_simulated, policy), (defaultRetryStatus, ()), range(n + 1)))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicy)  #525 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _simulated(  #535 (line in Coconut source)
    policy: RetryPolicyM,  #536 (line in Coconut source)
    so_far: (_coconut.typing.Tuple[RetryStatus, T.Tuple[T.Any, ...]]),  #537 (line in Coconut source)
    i: int  #538 (line in Coconut source)
    ) -> T.Any:  #539 (line in Coconut source)
    _coconut_where_status_0, _coconut_where_delays_0 = so_far  #546 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda delay: (  #540 (line in Coconut source)
        RetryStatus(  #541 (line in Coconut source)
            i + 1, min(_coconut_where_status_0.rsCumulativeDelay + fromMaybe(0, delay), _LONGEST), delay),  #542 (line in Coconut source)
        (*_coconut_where_delays_0, (i, delay))),  #544 (line in Coconut source)
        policy.getRetryPolicyM(_coconut_where_status_0))  #540 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simulated)  #535 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def simulatePolicyPP(n: int, policy: RetryPolicyM) -> IO[Unit]:  #549 (line in Coconut source)
    """
    simulatePolicyPP :: Int -> RetryPolicyM IO -> IO ()
    -- prints what simulatePolicy gives
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of((bind))(((bind)(simulatePolicy(n, policy), _report)), IO.__pure__)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simulatePolicyPP)  #549 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def _report(delays: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Maybe[int]])]) -> IO[Unit]:  #557 (line in Coconut source)
    if TYPE_CHECKING:  #558 (line in Coconut source)
        _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #558 (line in Coconut source)
    else:  #558 (line in Coconut source)
        @_coconut_tco  #558 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #558 (line in Coconut source)
        def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #558 (line in Coconut source)
                _coconut_match_set_name_delay = _coconut.unmatched  #558 (line in Coconut source)
                i = _coconut.unmatched  #558 (line in Coconut source)
                delay = _coconut.unmatched  #558 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #558 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #558 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #558 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_17[0]  #558 (line in Coconut source)
            _coconut_match_set_name_delay = _coconut_match_temp_17[1]  #558 (line in Coconut source)
            if _coconut_match_kwargs:  #558 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, delay))', _coconut_match_args, _coconut_match_kwargs)  #558 (line in Coconut source)
            i = _coconut_match_set_name_i  #558 (line in Coconut source)
            delay = _coconut_match_set_name_delay  #558 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #558 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, delay))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #558 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")  #558 (line in Coconut source)

    return _coconut_tail_call_of((seqM))(mapM_((((lambda _coconut_lambda_arg_0: ([(putStrLn(f"{i}: {maybe('Inhibit', _milliseconds, delay)}")) for [i, delay] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)), delays), putStrLn(  #558 (line in Coconut source)
        "Total cumulative delay would be: "  #559 (line in Coconut source)
        + _milliseconds(min(sum((fromMaybe(0, delay) for _, delay in delays)), _LONGEST))))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #557 (line in Coconut source)


def _milliseconds(delay: int) -> str:  #564 (line in Coconut source)
    return (f"{delay}us" if delay < 1000 else f"{delay / 1000}ms")  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_milliseconds)  #564 (line in Coconut source)


__all__ = [  #569 (line in Coconut source)
    "DontRetry",  #570 (line in Coconut source)
    "ConsultPolicy",  #571 (line in Coconut source)
    "ConsultPolicyOverrideDelay",  #572 (line in Coconut source)
    "Handler",  #573 (line in Coconut source)
    "RetryStatus",  #574 (line in Coconut source)
    "defaultRetryStatus",  #575 (line in Coconut source)
    "rsIterNumber",  #576 (line in Coconut source)
    "rsCumulativeDelay",  #577 (line in Coconut source)
    "rsPreviousDelay",  #578 (line in Coconut source)
    "rsIterNumberL",  #579 (line in Coconut source)
    "rsCumulativeDelayL",  #580 (line in Coconut source)
    "rsPreviousDelayL",  #581 (line in Coconut source)
    "RetryPolicyM",  #582 (line in Coconut source)
    "RetryPolicy",  #583 (line in Coconut source)
    "retryPolicy",  #584 (line in Coconut source)
    "limitRetries",  #585 (line in Coconut source)
    "constantDelay",  #586 (line in Coconut source)
    "exponentialBackoff",  #587 (line in Coconut source)
    "fullJitterBackoff",  #588 (line in Coconut source)
    "fibonacciBackoff",  #589 (line in Coconut source)
    "retryPolicyDefault",  #590 (line in Coconut source)
    "natTransformRetryPolicy",  #591 (line in Coconut source)
    "limitRetriesByDelay",  #592 (line in Coconut source)
    "limitRetriesByCumulativeDelay",  #593 (line in Coconut source)
    "capDelay",  #594 (line in Coconut source)
    "applyPolicy",  #595 (line in Coconut source)
    "applyAndDelay",  #596 (line in Coconut source)
    "RetryAction",  #597 (line in Coconut source)
    "toRetryAction",  #598 (line in Coconut source)
    "resumeRetryingDynamic",  #599 (line in Coconut source)
    "resumeRetrying",  #600 (line in Coconut source)
    "retrying",  #601 (line in Coconut source)
    "retryingDynamic",  #602 (line in Coconut source)
    "resumeRecoveringDynamic",  #603 (line in Coconut source)
    "resumeRecovering",  #604 (line in Coconut source)
    "recovering",  #605 (line in Coconut source)
    "recoveringDynamic",  #606 (line in Coconut source)
    "skipAsyncExceptions",  #607 (line in Coconut source)
    "resumeRecoverAll",  #608 (line in Coconut source)
    "recoverAll",  #609 (line in Coconut source)
    "stepping",  #610 (line in Coconut source)
    "retryOnError",  #611 (line in Coconut source)
    "logRetries",  #612 (line in Coconut source)
    "defaultLogMsg",  #613 (line in Coconut source)
    "simulatePolicy",  #614 (line in Coconut source)
    "simulatePolicyPP"]  #615 (line in Coconut source)
