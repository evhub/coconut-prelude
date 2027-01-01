#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2a2b0d0

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
        if (defines)(_coconut_case_example_0, "__controlT__"):  #54 (line in Coconut source)
            return method(_coconut_case_example_0, "__controlT__")(func)  #55 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #56 (line in Coconut source)
        return noInstance("MonadTransControl", _coconut_case_example_1)  #56 (line in Coconut source)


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
                if (defines)(example, "__controlT__"):  #54 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(func)  #55 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #56 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                example = _coconut_match_set_name_example  #56 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadTransControl", example)  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _controlT_at', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #59 (line in Coconut source)
def controlT(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #59 (line in Coconut source)
    """
    controlT :: (MonadTransControl t, Monad m) => (Run t -> m (StT t a)) -> t m a
    -- func gets a function that runs an action in the inner monad, giving
    --  its result and the state of this layer, which controlT restores
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("controlT", _coconut_partial(_controlT_at, func))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(controlT)  #59 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def liftWith(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #68 (line in Coconut source)
    """
    liftWith :: (MonadTransControl t, Monad m) => (Run t -> m a) -> t m a
    -- controlT, for a func whose result isn't something that run returned
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(controlT)(lambda run: (bind)(func(run), (lambda x: run(pure(x)))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftWith)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def restoreT(m: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    restoreT :: (MonadTransControl t, Monad m) => m (StT t a) -> t m a
    -- an action in the inner monad that returns what run did
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(controlT)(lambda _: m)  #81 (line in Coconut source)


# For a whole stack:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restoreT)  #76 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def _control_at(func: _coconut.typing.Callable[[Run], T.Any], example: T.Any) -> T.Any:  #87 (line in Coconut source)

        _coconut_case_example_2 = example  #89 (line in Coconut source)
        if (defines)(_coconut_case_example_2, "__controlT__"):  #89 (line in Coconut source)
            return method(_coconut_case_example_2, "__controlT__")(  #90 (line in Coconut source)
                lambda run: control(lambda run_base: func(_coconut_base_compose(run, (run_base, 0, False)))))  #91 (line in Coconut source)
        base = _coconut_sentinel  #93 (line in Coconut source)
        return (asTypeOf)(func(lambda m: (asTypeOf)(m, base)), base)  #93 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 func, example', {"func": '_coconut.typing.Callable[[Run], T.Any]', "example": 'T.Any', "return": 'T.Any'})  #87 (line in Coconut source)
    def _control_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #89 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                example = _coconut_match_set_name_example  #89 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #89 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(  #90 (line in Coconut source)
                        lambda run: control(lambda run_base: func(_coconut_base_compose(run, (run_base, 0, False)))))  #91 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_1 = False  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("base" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #93 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("base")  #93 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #93 (line in Coconut source)
                _coconut_match_set_name_base = _coconut_match_temp_6  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                func = _coconut_match_set_name_func  #93 (line in Coconut source)
                base = _coconut_match_set_name_base  #93 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(func(lambda m: (asTypeOf)(m, base)), base)  #93 (line in Coconut source)



        if _coconut_match_check_1 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _control_at', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




@_coconut_tco  #96 (line in Coconut source)
def control(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #96 (line in Coconut source)
    """
    control :: MonadBaseControl b m => (RunInBase m b -> b (StM m a)) -> m a
    -- controlT, through every layer down to the monad at the base
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("control", _coconut_partial(_control_at, func))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(control)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def liftBaseWith(func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #104 (line in Coconut source)
    """
    liftBaseWith :: MonadBaseControl b m => (RunInBase m b -> b a) -> m a
    -- control, for a func whose result isn't something that run returned,
    --  e.g. liftBaseWith(run => forkIO(void(run(action))))
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: (bind)(func(run), (lambda x: run(pure(x)))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBaseWith)  #104 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def restoreM(m: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    restoreM :: MonadBaseControl b m => b (StM m a) -> m a
    -- an action in the base monad that returns what run did
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda _: m)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restoreM)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def liftBaseOp(op: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #121 (line in Coconut source)
    """
    liftBaseOp :: MonadBaseControl b m => ((a -> b (StM m c)) -> b (StM m d)) -> (a -> m c) -> m d
    -- e.g. liftBaseOp(bracket$(acquire, release), use), where only use is
    --  an action in the whole stack
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: op(_coconut_base_compose(func, (run, 0, False))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBaseOp)  #121 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def liftBaseOp_(op: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    liftBaseOp_ :: MonadBaseControl b m => (b (StM m a) -> b (StM m c)) -> m a -> m c
    -- e.g. liftBaseOp_(mask_, action)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(control)(lambda run: op(run(action)))  #135 (line in Coconut source)


# How to lift each class's operations through a transformer t (an instance
#  or a class), given the operation in the inner monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftBaseOp_)  #130 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _layer(t: T.Any, func: _coconut.typing.Callable[[Run], T.Any]) -> T.Any:  #142 (line in Coconut source)
    return _coconut_tail_call_of(method(t, "__controlT__"))(func)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layer)  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _restored(t: T.Any, state: T.Any) -> T.Any:  #145 (line in Coconut source)
    """The action that puts back a state that run returned, and gives its result."""  #146 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda _: pure(state))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restored)  #145 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _result(t: T.Any, state: T.Any) -> Maybe[T.Any]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(method(t, "__resultT__"))(state)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _lift_op(t: T.Any, op: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #153 (line in Coconut source)
    """Applies op, which changes an action without looking at its result, to m."""  #154 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: op(run(m)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_op)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _lift_catch(t: T.Any, catch: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #158 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: catch(run(m), _coconut_base_compose(handler, (run, 0, False))))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_catch)  #158 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _lift_listen(t: T.Any, listen: T.Any, m: T.Any) -> T.Any:  #162 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #163 (line in Coconut source)
        else:  #163 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #163 (line in Coconut source)
            except _coconut.NameError: pass  #163 (line in Coconut source)
        @_coconut_tco  #163 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #163 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_set_name_state = _coconut.unmatched  #163 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #163 (line in Coconut source)
                state = _coconut.unmatched  #166 (line in Coconut source)
                w = _coconut.unmatched  #166 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #163 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, w))', _coconut_match_args, _coconut_match_kwargs)  #163 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #163 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #163 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, w))', _coconut_match_args, _coconut_match_kwargs)  #163 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_match_temp_7[0]  #163 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_7[1]  #163 (line in Coconut source)
            if _coconut_match_kwargs:  #163 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((state, w))', _coconut_match_args, _coconut_match_kwargs)  #163 (line in Coconut source)
            state = _coconut_match_set_name_state  #163 (line in Coconut source)
            w = _coconut_match_set_name_w  #163 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #163 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #163 (line in Coconut source)
            return _coconut_tail_call_of(run)(fmap(lambda a: (a, w), _restored(t, state)))  #166 (line in Coconut source)

        return _coconut_lambda_0  #163 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(  #163 (line in Coconut source)
        t,  #164 (line in Coconut source)
        lambda run: (bind)(listen(run(m)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #165 (line in Coconut source)
            (lambda: (lambda: run, ))))))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_listen)  #162 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _lift_pass(t: T.Any, pass_: T.Any, m: T.Any) -> T.Any:  #171 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(t, lambda run: pass_((bind)(run(m), (lambda state: fmap(  #172 (line in Coconut source)
        lambda new_state: (new_state, _pass_func(_result(t, state))),  #173 (line in Coconut source)
        run(fmap(_coconut.operator.itemgetter((0)), _restored(t, state))))))))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_pass)  #171 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    def _pass_func(result: Maybe[T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #178 (line in Coconut source)
        """The function that pass_ applies to the output (none, if the layer failed)."""  #178 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        if _coconut.isinstance(result, Just) and _coconut.bool():  #181 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #181 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #181 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #181 (line in Coconut source)
            func = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #181 (line in Coconut source)
            return func  #181 (line in Coconut source)
        return (lambda w: w)  #182 (line in Coconut source)


else:  #178 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Maybe[T.Any]', "return": '(_coconut.typing.Callable[[T.Any], T.Any])'})  #178 (line in Coconut source)
    def _pass_func(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """The function that pass_ applies to the output (none, if the layer failed)."""  #178 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        if not _coconut_match_check_2:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #181 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #181 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #181 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #181 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_10[1]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_2 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #181 (line in Coconut source)
                        _coconut_match_check_2 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                func = _coconut_match_set_name_func  #181 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #181 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((_, func)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)

                return func  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)

                return (lambda w: w)  #182 (line in Coconut source)



        if not _coconut_match_check_2:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pass_func', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #178 (line in Coconut source)




@_coconut_tco  #185 (line in Coconut source)
def _lift_callCC(t: T.Any, callCC: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #185 (line in Coconut source)
    """Escaping keeps the state of this layer, as mtl's callCC does (transformers' liftCallCC')."""  #186 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(  #187 (line in Coconut source)
        t,  #188 (line in Coconut source)
        lambda run: callCC(  #189 (line in Coconut source)
            lambda k: run(  #190 (line in Coconut source)
                func(lambda a: _layer(t, lambda run_there: (bind)(run_there(pure(a)), k))))))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_callCC)  #185 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _lift_callCC_reset(t: T.Any, callCC: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #197 (line in Coconut source)
    """Escaping goes back to the state that callCC was called in (transformers' liftCallCC)."""  #198 (line in Coconut source)
    return _coconut_tail_call_of(_layer)(  #199 (line in Coconut source)
        t,  #200 (line in Coconut source)
        lambda run: callCC(  #201 (line in Coconut source)
            lambda k: run(  #202 (line in Coconut source)
                func(lambda a: _layer(t, lambda _: (bind)(run(pure(a)), k))))))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift_callCC_reset)  #197 (line in Coconut source)


__all__ = [  #209 (line in Coconut source)
    "MonadTransControl",  #210 (line in Coconut source)
    "controlT",  #211 (line in Coconut source)
    "liftWith",  #212 (line in Coconut source)
    "restoreT",  #213 (line in Coconut source)
    "control",  #214 (line in Coconut source)
    "liftBaseWith",  #215 (line in Coconut source)
    "restoreM",  #216 (line in Coconut source)
    "liftBaseOp",  #217 (line in Coconut source)
    "liftBaseOp_"]  #218 (line in Coconut source)
