#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f3a8862

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/Random/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Random.Class (the MonadRandom package): the class of monads with
random numbers. IO has them, a RandT does, and so does any transformer whose
inner monad does.

A type of your own can define __getRandomWith__, a static method that gives an
action from a function of a generator, which gives a value and the next one;
and __interleave__, for MonadInterleave.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)

from prelude.base.classes import ByType  #14 (line in Coconut source)
from prelude.base.classes import asActionOf  #14 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.foldable import find  #15 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import controlT  #20 (line in Coconut source)
from prelude.System.Random import genWord64  #21 (line in Coconut source)
from prelude.System.Random import getStdRandom  #21 (line in Coconut source)
from prelude.System.Random import random  #21 (line in Coconut source)
from prelude.System.Random import randomR  #21 (line in Coconut source)
from prelude.System.Random import randomRs  #21 (line in Coconut source)
from prelude.System.Random import randoms  #21 (line in Coconut source)
from prelude.System.Random import split  #21 (line in Coconut source)


class MonadRandom(T.Protocol):  #26 (line in Coconut source)
    """
    class Monad m => MonadRandom m where
        getRandomR :: Random a => (a, a) -> m a
        getRandom :: Random a => m a
        getRandomRs :: Random a => (a, a) -> m [a]
        getRandoms :: Random a => m [a]
    -- all of which are __getRandomWith__(func), an action that gives what
    --  func makes of the generator, and leaves the generator that it returns
    """  #35 (line in Coconut source)
    @staticmethod  #36 (line in Coconut source)
    def __getRandomWith__(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], /) -> T.Any:  #37 (line in Coconut source)
        ...  #37 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #37 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #37 (line in Coconut source)

class MonadInterleave(MonadRandom, T.Protocol):  #40 (line in Coconut source)
    """
    class MonadRandom m => MonadInterleave m where
        interleave :: m a -> m a
    """  #44 (line in Coconut source)
    def __interleave__(self) -> T.Any:  #45 (line in Coconut source)
        ...  #45 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #45 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def _random_at(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], example: T.Any) -> T.Any:  #48 (line in Coconut source)

        _coconut_case_example_0 = example  #50 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__getRandomWith__"):  #53 (line in Coconut source)
            return method(_coconut_case_example_0, "__getRandomWith__")(func)  #54 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_0):  #55 (line in Coconut source)
            return getStdRandom(func)  #55 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #56 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #56 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #56 (line in Coconut source)
                getRandomWith(func))  #57 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #59 (line in Coconut source)
        return noInstance("MonadRandom", _coconut_case_example_2)  #59 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 func, example', {"func": '_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]', "example": 'T.Any', "return": 'T.Any'})  #48 (line in Coconut source)
    def _random_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                func = _coconut_match_set_name_func  #50 (line in Coconut source)
                example = _coconut_match_set_name_example  #50 (line in Coconut source)
                if (defines)(example, "__getRandomWith__"):  #53 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__getRandomWith__"))(func)  #54 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #55 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], IO):  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                func = _coconut_match_set_name_func  #55 (line in Coconut source)

                return _coconut_tail_call_of(getStdRandom)(func)  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #56 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #56 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_2  #56 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                func = _coconut_match_set_name_func  #56 (line in Coconut source)
                example = _coconut_match_set_name_example  #56 (line in Coconut source)
                if (defines)(example, "__lift__"):  #56 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #56 (line in Coconut source)
                        getRandomWith(func))  #57 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #59 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                example = _coconut_match_set_name_example  #59 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadRandom", example)  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _random_at', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




@_coconut_tco  #62 (line in Coconut source)
def getRandomWith(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #62 (line in Coconut source)
    """
    getRandomWith :: MonadRandom m => (forall g. RandomGen g => g -> (a, g)) -> m a
    -- what a function makes of the generator, such as uniformShuffleList$(xs)
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("getRandomWith", _coconut_partial(_random_at, func))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRandomWith)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def getRandomR(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #70 (line in Coconut source)
    """
    getRandomR :: (MonadRandom m, Random a) => (a, a) -> m a
    -- between two bounds, which are included
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(getRandomWith)(_coconut_partial(randomR, bounds))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRandomR)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def getRandom(tp: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    getRandom :: (MonadRandom m, Random a) => m a
    -- a value of a type
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(getRandomWith)(_coconut_partial(random, tp))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRandom)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _with_own(func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #86 (line in Coconut source)
    """What a function makes of a generator that nothing else uses."""  #87 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_match_set_name_ours = _coconut.unmatched  #88 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #88 (line in Coconut source)
            ours = _coconut.unmatched  #88 (line in Coconut source)
            rest = _coconut.unmatched  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((ours, rest))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_args[0]  #88 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((ours, rest))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        _coconut_match_set_name_ours = _coconut_match_temp_5[0]  #88 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #88 (line in Coconut source)
        if _coconut_match_kwargs:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((ours, rest))', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
        ours = _coconut_match_set_name_ours  #88 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #88 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #88 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ours, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
        return (func(ours), rest)  #88 (line in Coconut source)

    return _coconut_tail_call_of(getRandomWith)(_coconut_base_compose(split, ((_coconut_lambda_0), 0, False)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_own)  #86 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def getRandomRs(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #91 (line in Coconut source)
    """
    getRandomRs :: (MonadRandom m, Random a) => (a, a) -> m [a]
    -- an infinite iterator
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_with_own)(_coconut_partial(randomRs, bounds))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRandomRs)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def getRandoms(tp: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    getRandoms :: (MonadRandom m, Random a) => m [a]
    -- an infinite iterator
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_with_own)(_coconut_partial(randoms, tp))  #104 (line in Coconut source)


#: getSplit :: MonadSplit g m => m g
#: -- a generator of your own
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRandoms)  #99 (line in Coconut source)


getSplit: T.Any = _with_own(ident)  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def _interleaved(m: T.Any, example: T.Any) -> T.Any:  #112 (line in Coconut source)

        _coconut_case_m_0 = m  #114 (line in Coconut source)
        _coconut_case_example_3 = example  #114 (line in Coconut source)
        if (defines)(_coconut_case_example_3, "__interleave__"):  #114 (line in Coconut source)
            return method((asActionOf)(_coconut_case_m_0, _coconut_case_example_3), "__interleave__")()  #115 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #116 (line in Coconut source)
        _coconut_case_m_1 = m  #116 (line in Coconut source)
        if (defines)(_coconut_case_example_4, "__controlT__"):  #116 (line in Coconut source)
            return (asActionOf)(controlT(lambda run: interleave(run(_coconut_case_m_1))), _coconut_case_example_4)  #117 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #118 (line in Coconut source)
        return noInstance("MonadInterleave", _coconut_case_example_5)  #118 (line in Coconut source)


else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('0 m, example', {"m": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #112 (line in Coconut source)
    def _interleaved(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #114 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #114 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_6  #114 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                m = _coconut_match_set_name_m  #114 (line in Coconut source)
                example = _coconut_match_set_name_example  #114 (line in Coconut source)
                if (defines)(example, "__interleave__"):  #114 (line in Coconut source)

                    return _coconut_tail_call_of(method((asActionOf)(m, example), "__interleave__"))()  #115 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_1 = False  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #116 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #116 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_8  #116 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_9  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                m = _coconut_match_set_name_m  #116 (line in Coconut source)
                example = _coconut_match_set_name_example  #116 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #116 (line in Coconut source)

                    return _coconut_tail_call_of((asActionOf))(controlT(lambda run: interleave(run(m))), example)  #117 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_1 = False  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #118 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_10  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                example = _coconut_match_set_name_example  #118 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadInterleave", example)  #118 (line in Coconut source)



        if _coconut_match_check_1 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interleaved', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #121 (line in Coconut source)
def interleave(m: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    interleave :: MonadInterleave m => m a -> m a
    -- an action whose numbers come from a generator of its own, so that how
    --  many it needs changes nothing after it
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("interleave", _coconut_partial(_interleaved, m))  #127 (line in Coconut source)


# Choosing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleave)  #121 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _the_choice(name: str, found: Maybe[T.Any]) -> T.Any:  #133 (line in Coconut source)
        """What was chosen, or an error in the function that didn't find anything."""  #133 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #133 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #133 (line in Coconut source)
                pass  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                _coconut.match_must_be_total(found)  #133 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #136 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #136 (line in Coconut source)
            return pure(x)  #136 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #137 (line in Coconut source)
            raise ErrorCall(  #138 (line in Coconut source)
                f"Control.Monad.Random.Class.{name}: empty collection, or total weight <= 0")  #139 (line in Coconut source)


        raise _coconut.NotImplementedError  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('2 name, found', {"name": 'str', "found": 'Maybe[T.Any]', "return": 'T.Any'})  #133 (line in Coconut source)
    def _the_choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """What was chosen, or an error in the function that didn't find anything."""  #133 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not _coconut_match_check_2:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #136 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_2 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #136 (line in Coconut source)
                        _coconut_match_check_2 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #136 (line in Coconut source)
            if _coconut_match_check_2:  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)

                return _coconut_tail_call_of(pure)(x)  #136 (line in Coconut source)

        if not _coconut_match_check_2:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #137 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_2 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #137 (line in Coconut source)
                        _coconut_match_check_2 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Nothing, 'Nothing', 0, ())  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                name = _coconut_match_set_name_name  #137 (line in Coconut source)

                raise ErrorCall(  #138 (line in Coconut source)
                    f"Control.Monad.Random.Class.{name}: empty collection, or total weight <= 0")  #139 (line in Coconut source)



        if not _coconut_match_check_2:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _the_choice', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #133 (line in Coconut source)




@_coconut_tco  #143 (line in Coconut source)
def fromListMay(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #143 (line in Coconut source)
    """
    fromListMay :: MonadRandom m => [(a, Rational)] -> m (Maybe a)
    -- one of some values, by how much each weighs, or Nothing if together
    --  they weigh nothing
    """  #148 (line in Coconut source)
    _coconut_where_pairs_0 = list(xs)  #156 (line in Coconut source)
    _coconut_where_ends_0 = list(scan((_coconut.operator.add), [_Fraction(weight) for _, weight in _coconut_where_pairs_0]))  #157 (line in Coconut source)
    _coconut_where_total_0 = _coconut_where_ends_0[-1] if _coconut_where_ends_0 else 0  #158 (line in Coconut source)

    @_coconut_tco  #160 (line in Coconut source)
    def _coconut_where__at_0(point: _Fraction) -> Maybe[T.Any]:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(end >= point) for [_coconut_wildcard, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #161 (line in Coconut source)
        else:  #160 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut.unmatched  #160 (line in Coconut source)
                    end = _coconut.unmatched  #161 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, end))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #160 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, end))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_15[1]  #160 (line in Coconut source)
                if _coconut_match_kwargs:  #160 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, end))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
                end = _coconut_match_set_name_end  #160 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #160 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, end))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
                return end >= point  #161 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)),  #162 (line in Coconut source)
            find((((lambda _coconut_lambda_arg_0: ([(end >= point) for [_coconut_wildcard, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), zip((x for x, _ in _coconut_where_pairs_0), _coconut_where_ends_0)))  #161 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__at_0, None, lambda: {"_Fraction": lambda: _Fraction, "Maybe": lambda: Maybe, "T": lambda: T})  #160 (line in Coconut source)


    if _coconut_where_total_0 > 0:  #150 (line in Coconut source)
        return _coconut_tail_call_of((bind))(getRandomWith(genWord64),  #150 (line in Coconut source)
                (lambda word: pure(_coconut_where__at_0(_coconut_where_total_0 * (1 - _Fraction(word, 2**64 - 1))))))  #151 (line in Coconut source)
    return _coconut_tail_call_of(pure)(nothing)  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListMay)  #143 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #166 (line in Coconut source)
    """
    fromList :: MonadRandom m => [(a, Rational)] -> m a
    -- fromList([("rain", 1), ("sun", 3)])
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of((bind))(fromListMay(xs), _coconut_partial(_the_choice, "fromList"))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def weightedMay(xs: T.Any) -> T.Any:  #174 (line in Coconut source)
    """
    weightedMay :: (Foldable t, MonadRandom m) => t (a, Rational) -> m (Maybe a)
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(fromListMay)(toList(xs))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weightedMay)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def weighted(xs: T.Any) -> T.Any:  #181 (line in Coconut source)
    """
    weighted :: (Foldable t, MonadRandom m) => t (a, Rational) -> m a
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of((bind))(weightedMay(xs), _coconut_partial(_the_choice, "weighted"))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighted)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def uniformMay(xs: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    uniformMay :: (Foldable t, MonadRandom m) => t a -> m (Maybe a)
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(fromListMay)([(x, 1) for x in toList(xs)])  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformMay)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def uniform(xs: T.Any) -> T.Any:  #195 (line in Coconut source)
    """
    uniform :: (Foldable t, MonadRandom m) => t a -> m a
    -- any of the values, all as likely as each other
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of((bind))(uniformMay(xs), _coconut_partial(_the_choice, "uniform"))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniform)  #195 (line in Coconut source)


__all__ = [  #203 (line in Coconut source)
    "MonadRandom",  #204 (line in Coconut source)
    "MonadInterleave",  #205 (line in Coconut source)
    "getRandomWith",  #206 (line in Coconut source)
    "getRandomR",  #207 (line in Coconut source)
    "getRandom",  #208 (line in Coconut source)
    "getRandomRs",  #209 (line in Coconut source)
    "getRandoms",  #210 (line in Coconut source)
    "getSplit",  #211 (line in Coconut source)
    "interleave",  #212 (line in Coconut source)
    "fromList",  #213 (line in Coconut source)
    "fromListMay",  #214 (line in Coconut source)
    "weighted",  #215 (line in Coconut source)
    "weightedMay",  #216 (line in Coconut source)
    "uniform",  #217 (line in Coconut source)
    "uniformMay"]  #218 (line in Coconut source)
