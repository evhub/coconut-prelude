#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5bf7eac3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Control.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Control: running functions that take actions, like
catch, mask, forkIO, and timeout, in a stack of monad transformers (as in
the monad-control package).

control gives you a function run, which turns an action in the whole stack
into one in the base monad (such as IO) that also returns the state of the
layers above it, and restores that state from the result:

    # timeout, for any stack of transformers over IO
    control(run => fmap(fromJust, timeout(1000, run(action))))

Instances: a transformer defines a static __controlT__(func) method (which
is controlT, for one layer) and a static __resultT__(state) method, which
gives Just the result in the state that run returns, or Nothing if the
layer failed (such as ExceptT with a Left). The prelude also uses these to
lift the other classes' operations through a transformer that doesn't
define its own version: local, listen, pass_, catchError, callCC, and
Control.Monad.Catch's catch, mask, and generalBracket.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.instances import defines  #24 (line in Coconut source)
from prelude.base.instances import method  #24 (line in Coconut source)
from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.classes import asTypeOf  #25 (line in Coconut source)
from prelude.base.classes import ByType  #25 (line in Coconut source)
from prelude.base.classes import noInstance  #25 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Run = _coconut.TypeAliasType("Run", '_coconut.typing.Callable[[T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Run = _coconut_type_alias('Run', '_coconut.typing.Callable[[T.Any], T.Any]', _coconut.globals())  #28 (line in Coconut source)



class MonadTransControl(T.Protocol):  #31 (line in Coconut source)
    """
    class MonadTrans t => MonadTransControl t where
        liftWith :: Monad m => (Run t -> m a) -> t m a
        restoreT :: Monad m => m (StT t a) -> t m a
    -- implemented by the static methods __controlT__, from which liftWith
    --  and restoreT come, and __resultT__
    """  #38 (line in Coconut source)
    @staticmethod  #39 (line in Coconut source)
    def __controlT__(func: _coconut.typing.Callable[[Run], T.Any], /) -> T.Any:  #40 (line in Coconut source)
        ...  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __resultT__(state: T.Any, /) -> Maybe[T.Any]:  #43 (line in Coconut source)
        ...  #43 (line in Coconut source)


    # For one transformer:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #43 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _controlT_at(func: _coconut.typing.Callable[[Run], T.Any], example: T.Any) -> T.Any:  #49 (line in Coconut source)

        _coconut_case_example_0 = example  #51 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__controlT__"):  #53 (line in Coconut source)
            return method(_coconut_case_example_0, "__controlT__")(func)  #54 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #55 (line in Coconut source)
        return noInstance("MonadTransControl", _coconut_case_example_1)  #55 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('0 func, example', {"func": '_coconut.typing.Callable[[Run], T.Any]', "example": 'T.Any', "return": 'T.Any'})  #49 (line in Coconut source)
    def _controlT_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #51 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #51 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                func = _coconut_match_set_name_func  #51 (line in Coconut source)
                example = _coconut_match_set_name_example  #51 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #53 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(func)  #54 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #55 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                example = _coconut_match_set_name_example  #55 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadTransControl", example)  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _controlT_at', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #58 (line in Coconut source)
def controlT(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #58 (line in Coconut source)
    """
    controlT :: (MonadTransControl t, Monad m) => (Run t -> m (StT t a)) -> t m a
    -- func gets a function that runs an action in the inner monad, giving
    --  its result and the state of this layer, which controlT restores
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("controlT", _coconut_partial(_controlT_at, func))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(controlT)  #58 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def liftWith(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #67 (line in Coconut source)
    """
    liftWith :: (MonadTransControl t, Monad m) => (Run t -> m a) -> t m a
    -- controlT, for a func whose result isn't something that run returned
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(controlT)(lambda run: (bind)(func(run), (lambda x: run(pure(x)))))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftWith)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def restoreT(m: T.Any) -> T.Any:  #75 (line in Coconut source)
    """
    restoreT :: (MonadTransControl t, Monad m) => m (StT t a) -> t m a
    -- an action in the inner monad that returns what run did
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(controlT)(lambda _: m)  #80 (line in Coconut source)


# For a whole stack:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restoreT)  #75 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _control_at(func: _coconut.typing.Callable[[Run], T.Any], example: T.Any) -> T.Any:  #86 (line in Coconut source)

        _coconut_case_example_2 = example  #88 (line in Coconut source)
        if (defines)(_coconut_case_example_2, "__controlT__"):  #88 (line in Coconut source)
            return method(_coconut_case_example_2, "__controlT__")(  #89 (line in Coconut source)
                lambda run: control(lambda run_base: func(_coconut_base_compose(run, (run_base, 0, False)))))  #90 (line in Coconut source)
        base = _coconut_sentinel  #92 (line in Coconut source)
        return (asTypeOf)(func(lambda m: (asTypeOf)(m, base)), base)  #92 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('0 func, example', {"func": '_coconut.typing.Callable[[Run], T.Any]', "example": 'T.Any', "return": 'T.Any'})  #86 (line in Coconut source)
    def _control_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #88 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #88 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                func = _coconut_match_set_name_func  #88 (line in Coconut source)
                example = _coconut_match_set_name_example  #88 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #88 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(  #89 (line in Coconut source)
                        lambda run: control(lambda run_base: func(_coconut_base_compose(run, (run_base, 0, False)))))  #90 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_1 = False  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #92 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #92 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #92 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_6  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                func = _coconut_match_set_name_func  #92 (line in Coconut source)
                base = _coconut_match_set_name_base  #92 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(func(lambda m: (asTypeOf)(m, base)), base)  #92 (line in Coconut source)



        if _coconut_match_check_1 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _control_at', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




@_coconut_tco  #95 (line in Coconut source)
def control(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    control :: MonadBaseControl b m => (RunInBase m b -> b (StM m a)) -> m a
    -- controlT, through every layer down to the monad at the base
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("control", _coconut_partial(_control_at, func))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(control)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def liftBaseWith(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #103 (line in Coconut source)
    """
    liftBaseWith :: MonadBaseControl b m => (RunInBase m b -> b a) -> m a
    -- control, for a func whose result isn't something that run returned,
    --  e.g. liftBaseWith(run => forkIO(void(run(action))))
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(func(run), (lambda x: run(pure(x)))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBaseWith)  #103 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def restoreM(m: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    restoreM :: MonadBaseControl b m => b (StM m a) -> m a
    -- an action in the base monad that returns what run did
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda _: m)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restoreM)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def liftBaseOp(op: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #120 (line in Coconut source)
    """
    liftBaseOp :: MonadBaseControl b m => ((a -> b (StM m c)) -> b (StM m d)) -> (a -> m c) -> m d
    -- e.g. liftBaseOp(bracket$(acquire, release), use), where only use is
    --  an action in the whole stack
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: op(_coconut_base_compose(func, (run, 0, False))))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBaseOp)  #120 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def liftBaseOp_(op: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    liftBaseOp_ :: MonadBaseControl b m => (b (StM m a) -> b (StM m c)) -> m a -> m c
    -- e.g. liftBaseOp_(mask_, action)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: op(run(action)))  #134 (line in Coconut source)


# How to lift each class's operations through a transformer t (an instance
#  or a class), given the operation in the inner monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBaseOp_)  #129 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _layer(t: T.Any, func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #141 (line in Coconut source)
    return _coconut_tail_call_of(method(t, "__controlT__"))(func)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer)  #141 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _restored(t: T.Any, state: T.Any) -> T.Any:  #144 (line in Coconut source)
    """The action that puts back a state that run returned, and gives its result."""  #145 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda _: pure(state))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restored)  #144 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _result(t: T.Any, state: T.Any) -> Maybe[T.Any]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(method(t, "__resultT__"))(state)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #149 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _lift_op(t: T.Any, op: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #152 (line in Coconut source)
    """Applies op, which changes an action without looking at its result, to m."""  #153 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: op(run(m)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_op)  #152 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _lift_catch(t: T.Any, catch: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #157 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: catch(run(m), _coconut_base_compose(handler, (run, 0, False))))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_catch)  #157 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _lift_listen(t: T.Any, listen: T.Any, m: T.Any) -> T.Any:  #161 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #162 (line in Coconut source)
        else:  #162 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #162 (line in Coconut source)
            except _coconut.NameError: pass  #162 (line in Coconut source)
        @_coconut_tco  #162 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #162 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #162 (line in Coconut source)
                state = _coconut_sentinel  #162 (line in Coconut source)
                w = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, w))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #162 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, w))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_match_temp_7[0]  #162 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_7[1]  #162 (line in Coconut source)
            if _coconut_match_kwargs:  #162 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, w))', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)
            state = _coconut_match_set_name_state  #162 (line in Coconut source)
            w = _coconut_match_set_name_w  #162 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #162 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #162 (line in Coconut source)
            return _coconut_tail_call_of(run)(fmap(lambda a: (a, w), _restored(t, state)))  #165 (line in Coconut source)

        return _coconut_lambda_0  #162 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(  #162 (line in Coconut source)
        t,  #163 (line in Coconut source)
        lambda run: (bind)(listen(run(m)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #164 (line in Coconut source)
            (lambda: (lambda: run, ))))))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_listen)  #161 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _lift_pass(t: T.Any, pass_: T.Any, m: T.Any) -> T.Any:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: pass_((bind)(run(m), (lambda state: fmap(  #171 (line in Coconut source)
        lambda new_state: (new_state, _pass_func(_result(t, state))),  #172 (line in Coconut source)
        run(fmap(_coconut.operator.itemgetter((0)), _restored(t, state))))))))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_pass)  #170 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    def _pass_func(result: Maybe[T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #177 (line in Coconut source)
        """The function that pass_ applies to the output (none, if the layer failed)."""  #177 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #180 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #180 (line in Coconut source)
            func = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            return func  #180 (line in Coconut source)
        return (lambda w: w)  #181 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Maybe[T.Any]', "return": '(_coconut.typing.Callable[[T.Any], T.Any])'})  #177 (line in Coconut source)
    def _pass_func(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
        """The function that pass_ applies to the output (none, if the layer failed)."""  #177 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_2:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #180 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #180 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #180 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #180 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_10[1]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                func = _coconut_match_set_name_func  #180 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #180 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((_, func)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)

                return func  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)

                return (lambda w: w)  #181 (line in Coconut source)



        if _coconut_match_check_2 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pass_func', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




@_coconut_tco  #184 (line in Coconut source)
def _lift_callCC(t: T.Any, callCC: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #184 (line in Coconut source)
    """Escaping keeps the state of this layer, as mtl's callCC does (transformers' liftCallCC')."""  #185 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(  #186 (line in Coconut source)
        t,  #187 (line in Coconut source)
        lambda run: callCC(  #188 (line in Coconut source)
            lambda k: run(func(lambda a: _layer(t, lambda run_there: (bind)(run_there(pure(a)), k))))))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_callCC)  #184 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _lift_callCC_reset(t: T.Any, callCC: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #194 (line in Coconut source)
    """Escaping goes back to the state that callCC was called in (transformers' liftCallCC)."""  #195 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: callCC(lambda k: run(func(lambda a: _layer(t, lambda _: (bind)(run(pure(a)), k))))))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_callCC_reset)  #194 (line in Coconut source)


__all__ = [  #199 (line in Coconut source)
    "MonadTransControl",  #200 (line in Coconut source)
    "controlT",  #201 (line in Coconut source)
    "liftWith",  #202 (line in Coconut source)
    "restoreT",  #203 (line in Coconut source)
    "control",  #204 (line in Coconut source)
    "liftBaseWith",  #205 (line in Coconut source)
    "restoreM",  #206 (line in Coconut source)
    "liftBaseOp",  #207 (line in Coconut source)
    "liftBaseOp_"]  #208 (line in Coconut source)
