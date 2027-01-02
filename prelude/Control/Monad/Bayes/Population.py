#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeda9d367

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Population.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Population: many results of a model at once, with
weights, which can be resampled, so that the likely ones are kept.

    runPopulationT(resampleSystematic(withParticles(100, model)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from itertools import accumulate as _accumulate  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Monad import replicateM  #13 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import categorical  #14 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import logCategorical  #14 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import random  #14 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import score  #14 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniform  #14 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #21 (line in Coconut source)
from prelude.Control.Monad.Bayes.Weighted import runWeightedT  #22 (line in Coconut source)
from prelude.Numeric.Log import Log  #23 (line in Coconut source)
from prelude.Numeric.Log import toLog  #23 (line in Coconut source)
from prelude.Numeric.Log import sum as _logSum  #24 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    Particles = _coconut.TypeAliasType("Particles", 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, Log])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Particles = _coconut_type_alias('Particles', 'T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, Log])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #26 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_PopulationT(_coconut.typing.Tuple['Measure[Particles[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #29 (line in Coconut source)
        __match_args__ = ('run',)  #29 (line in Coconut source)
        def __new__(cls, run: 'Measure[Particles[_coconut_typevar_A_1]]'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def run(self) -> 'Measure[Particles[_coconut_typevar_A_1]]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_PopulationT(_coconut.NamedTuple("PopulationT", [("run", 'Measure[Particles[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class PopulationT(_coconut_data_fields_PopulationT[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #29 (line in Coconut source)
    """
    newtype PopulationT m a = PopulationT { getPopulationT :: WeightedT (ListT m) a }
    -- a model whose results are several, with weights. What's bound to it is
    --  done for each of them
    """  #34 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('run',)  #29 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        run: Measure[Particles[_coconut_typevar_A_1]]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #29 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #29 (line in Coconut source)
        __iter_getitem__ = None  #29 (line in Coconut source)

    @staticmethod  #36 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> PopulationT[_coconut_typevar_B_0]:  #37 (line in Coconut source)
        return PopulationT(  #37 (line in Coconut source)
            Measure.__pure__([(x, Log(0.0)),]))  #38 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> PopulationT[_coconut_typevar_B_1]:  #41 (line in Coconut source)
        return PopulationT(self.run.__fmap__(lambda particles: [(func(x), w) for x, w in particles]))  #42 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Union[PopulationT[_coconut_typevar_B_2], Measure[_coconut_typevar_B_2]]]) -> PopulationT[_coconut_typevar_B_2]:  #44 (line in Coconut source)
        return PopulationT(self.run.__bind__(lambda particles: _each(func, particles, 0, None)))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __lift__(  #48 (line in Coconut source)
        m: Measure[_coconut_typevar_B_3]) -> PopulationT[_coconut_typevar_B_3]:  #49 (line in Coconut source)
        return PopulationT(  #48 (line in Coconut source)
            m.__fmap__(lambda x: [(x, Log(0.0)),]))  #49 (line in Coconut source)


    def __repr__(self) -> str:  #52 (line in Coconut source)
        return "<PopulationT>"  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def _each(  #55 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #56 (line in Coconut source)
    particles: Particles[T.Any],  #57 (line in Coconut source)
    i: int,  #58 (line in Coconut source)
    done: T.Any  #59 (line in Coconut source)
    ) -> Measure[Particles[T.Any]]:  #60 (line in Coconut source)
    """What func does with each particle, from the one at i on."""  #61 (line in Coconut source)
    if i == len(particles):  #62 (line in Coconut source)
        return _coconut_tail_call_of(Measure.__pure__)(  #63 (line in Coconut source)
            [found for group in [*unfold(ident, done),][::-1] for found in group])  #64 (line in Coconut source)
    x, weight = particles[i]  #66 (line in Coconut source)
    return _coconut_tail_call_of(runPopulationT(func(x)).__bind__)(lambda found: (  #67 (line in Coconut source)
        _each(func, particles, i + 1, ([(y, weight * w) for y, w in found], done))))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #55 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def runPopulationT(m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_2], Measure[_coconut_typevar_A_2]]) -> Measure[Particles[_coconut_typevar_A_2]]:  #72 (line in Coconut source)
        """
    runPopulationT :: PopulationT m a -> m [(a, Log Double)]
    -- the results, with their weights
    """  #72 (line in Coconut source)

        if _coconut.isinstance(m, PopulationT):  #78 (line in Coconut source)
            run = m.run  #78 (line in Coconut source)
            return run  #78 (line in Coconut source)
        return runWeightedT(m).__fmap__(lambda particle: [particle,])  #79 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 m')  #72 (line in Coconut source)
    def runPopulationT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    runPopulationT :: PopulationT m a -> m [(a, Log Double)]
    -- the results, with their weights
    """  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PopulationT):  #78 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, PopulationT, 'PopulationT', 1)  #78 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_1[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                run = _coconut_match_set_name_run  #78 (line in Coconut source)

                return run  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #79 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_2  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                m = _coconut_match_set_name_m  #79 (line in Coconut source)

                return _coconut_tail_call_of(runWeightedT(m).__fmap__)(lambda particle: [particle,])  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runPopulationT[A]', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def explicitPopulation(  #82 (line in Coconut source)
    m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_3], Measure[_coconut_typevar_A_3]]  #83 (line in Coconut source)
    ) -> Measure[T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, float])]]:  #84 (line in Coconut source)
    """
    explicitPopulation :: Functor m => PopulationT m a -> m [(a, Double)]
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(runPopulationT(m).__fmap__)(lambda particles: [(x, float(w)) for x, w in particles])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitPopulation)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

def fromWeightedList(m: Measure[Particles[_coconut_typevar_A_4]]) -> PopulationT[_coconut_typevar_A_4]:  #91 (line in Coconut source)
    """
    fromWeightedList :: Monad m => m [(a, Log Double)] -> PopulationT m a
    """  #94 (line in Coconut source)
    return PopulationT(m)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromWeightedList)  #91 (line in Coconut source)


def spawn(n: int) -> PopulationT[Unit]:  #98 (line in Coconut source)
    """
    spawn :: Monad m => Int -> PopulationT m ()
    -- makes n of each, which share its weight
    """  #102 (line in Coconut source)
    return PopulationT(Measure.__pure__([((), toLog(1 / n)),] * n))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #98 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def withParticles(n: int, m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_5], Measure[_coconut_typevar_A_5]]) -> PopulationT[_coconut_typevar_A_5]:  #106 (line in Coconut source)
    """
    withParticles :: Monad m => Int -> PopulationT m a -> PopulationT m a
    -- a model done n times
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(spawn(n).__bind__)(lambda _: m)  #111 (line in Coconut source)


# Resampling:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withParticles)  #106 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #117 (line in Coconut source)

def _resampled(  #117 (line in Coconut source)
    resampler: _coconut.typing.Callable[[_coconut.typing.Sequence[float]], Measure[_coconut.typing.Iterable[int]]],  #118 (line in Coconut source)
    m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_6], Measure[_coconut_typevar_A_6]]  #119 (line in Coconut source)
    ) -> PopulationT[_coconut_typevar_A_6]:  #120 (line in Coconut source)
    """As many particles, of the same weight, which are chosen by theirs."""  #121 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def resample(particles: Particles[_coconut_typevar_A_6]) -> Measure[Particles[_coconut_typevar_A_6]]:  #123 (line in Coconut source)
        total = _logSum((w for _, w in particles))  #124 (line in Coconut source)
        if not total:  #125 (line in Coconut source)
            return _coconut_tail_call_of(Measure.__pure__)(particles)  #126 (line in Coconut source)
        share = total / len(particles)  #127 (line in Coconut source)
        return _coconut_tail_call_of(resampler([float(w / total) for _, w in particles]).__fmap__)(lambda chosen: (  #128 (line in Coconut source)
            [(particles[i][0], share) for i in chosen]))  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(resample, None, lambda: {"Particles": lambda: Particles, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6, "Measure": lambda: Measure})  #123 (line in Coconut source)


    return PopulationT(runPopulationT(m).__bind__(resample))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resampled)  #117 (line in Coconut source)


def _at_positions(positions: _coconut.typing.Iterable[float], weights: _coconut.typing.Sequence[float]) -> T.List[int]:  #135 (line in Coconut source)
    """Whose part of the weights each position (from 0 to 1, in order) is in."""  #136 (line in Coconut source)
    sums = [*_accumulate(weights),]  #137 (line in Coconut source)
    last = len(weights) - 1  #138 (line in Coconut source)

    @_coconut_tco  #140 (line in Coconut source)
    def advance(i: int, position: float) -> int:  #140 (line in Coconut source)
        while True:  #140 (line in Coconut source)
            if i < last and position >= sums[i]:  #141 (line in Coconut source)
                try:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = advance is _coconut_recursive_func_0  #141 (line in Coconut source)
                except _coconut.NameError:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = False  #141 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #141 (line in Coconut source)
                    (i, position,) = (i + 1, position,)  #141 (line in Coconut source)
                    continue  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    return _coconut_tail_call_of(advance)(i + 1, position)  #141 (line in Coconut source)
            return i  #141 (line in Coconut source)
            return None  #140 (line in Coconut source)

    _coconut_recursive_func_0 = advance  #140 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(advance, None, lambda: {"int": lambda: int, "float": lambda: float})  #140 (line in Coconut source)


    return [*scan(advance, positions, 0),][1:]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_positions)  #135 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def systematic(u: float, weights: _coconut.typing.Sequence[float]) -> T.List[int]:  #147 (line in Coconut source)
    """
    systematic :: Double -> Vector Double -> [Int]
    -- the indices chosen by evenly spaced positions, from one random number
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_at_positions)([(u + i) / len(weights) for i in range(len(weights))], weights)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(systematic)  #147 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def resampleSystematic(m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_7], Measure[_coconut_typevar_A_7]]) -> PopulationT[_coconut_typevar_A_7]:  #155 (line in Coconut source)
    """
    resampleSystematic :: MonadDistribution m => PopulationT m a -> PopulationT m a
    -- with one random number for all of them
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_resampled)(lambda weights: random.__fmap__(lambda u: systematic(u, weights)), m)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleSystematic)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def stratified(weights: _coconut.typing.Sequence[float]) -> Measure[T.List[int]]:  #163 (line in Coconut source)
    """
    stratified :: MonadDistribution m => Vector Double -> m [Int]
    -- the indices chosen by a random position in each of as many parts
    """  #167 (line in Coconut source)
    n = len(weights)  #168 (line in Coconut source)
    return _coconut_tail_call_of(replicateM(n, uniform(0, 1)).__fmap__)(  #169 (line in Coconut source)
        lambda us: _at_positions([(u + i) / n for i, u in enumerate(us)], weights))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stratified)  #163 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def resampleStratified(m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_8], Measure[_coconut_typevar_A_8]]) -> PopulationT[_coconut_typevar_A_8]:  #174 (line in Coconut source)
    """
    resampleStratified :: MonadDistribution m => PopulationT m a -> PopulationT m a
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(_resampled)(stratified, m)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleStratified)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def multinomial(weights: _coconut.typing.Sequence[float]) -> Measure[T.List[int]]:  #181 (line in Coconut source)
    """
    multinomial :: MonadDistribution m => Vector Double -> m [Int]
    -- as many indices as there are weights, chosen independently
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(replicateM)(len(weights), categorical(weights))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multinomial)  #181 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def resampleMultinomial(m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_9], Measure[_coconut_typevar_A_9]]) -> PopulationT[_coconut_typevar_A_9]:  #189 (line in Coconut source)
    """
    resampleMultinomial :: MonadDistribution m => PopulationT m a -> PopulationT m a
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_resampled)(multinomial, m)  #193 (line in Coconut source)


# Weights:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resampleMultinomial)  #189 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #199 (line in Coconut source)

def extractEvidence(m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_10], Measure[_coconut_typevar_A_10]]) -> PopulationT[_coconut_typevar_A_10]:  #199 (line in Coconut source)
    """
    extractEvidence :: Monad m => PopulationT m a -> PopulationT (WeightedT m) a
    -- moves the weight of all of the particles to a factor of the model that they're from
    """  #203 (line in Coconut source)

    @_coconut_tco  #205 (line in Coconut source)
    def normalized(particles: Particles[_coconut_typevar_A_10]) -> Measure[Particles[_coconut_typevar_A_10]]:  #205 (line in Coconut source)
        total = _logSum((w for _, w in particles))  #206 (line in Coconut source)
        return _coconut_tail_call_of(score(total).__fmap__)(  #207 (line in Coconut source)
            lambda _: [  #208 (line in Coconut source)
                (x, w / total if total else toLog(1 / len(particles)))  #209 (line in Coconut source)
                for x, w in particles])  #210 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalized, None, lambda: {"Particles": lambda: Particles, "_coconut_typevar_A_10": lambda: _coconut_typevar_A_10, "Measure": lambda: Measure})  #205 (line in Coconut source)


    return PopulationT(runPopulationT(m).__bind__(normalized))  #214 (line in Coconut source)


#: pushEvidence :: MonadFactor m => PopulationT m a -> PopulationT m a -- (it's
#: the same thing here, where every model can have factors)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractEvidence)  #199 (line in Coconut source)


pushEvidence = extractEvidence  #219 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def proper(m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_11], Measure[_coconut_typevar_A_11]]) -> Measure[_coconut_typevar_A_11]:  #222 (line in Coconut source)
    """
    proper :: MonadDistribution m => PopulationT m a -> WeightedT m a
    -- a model that gives one of the results, with the weight of all of them
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(runPopulationT(extractEvidence(m)).__bind__)(lambda particles: (  #227 (line in Coconut source)
        logCategorical([w for _, w in particles]).__fmap__(lambda i: particles[i][0])))  #228 (line in Coconut source)


#: collapse :: MonadMeasure m => PopulationT m a -> m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(proper)  #222 (line in Coconut source)


collapse = proper  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def evidence(m: _coconut.typing.Union[PopulationT[T.Any], Measure[T.Any]]) -> Measure[Log]:  #236 (line in Coconut source)
    """
    evidence :: Monad m => PopulationT m a -> m (Log Double)
    -- the weight of all of the results, which estimates how likely what the model was conditioned on is
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(runPopulationT(m).__fmap__)(lambda particles: _logSum((w for _, w in particles)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evidence)  #236 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #248 (line in Coconut source)
def popAvg(func: _coconut.typing.Callable[[_coconut_typevar_A_12], float], m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_12], Measure[_coconut_typevar_A_12]]) -> Measure[float]:  #244 (line in Coconut source)
    """
    popAvg :: Monad m => (a -> Double) -> PopulationT m a -> m Double
    -- the sum of a function of the results, by their weights
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(explicitPopulation(m).__fmap__)(lambda particles: sum((func(x) * w for x, w in particles)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popAvg)  #244 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #252 (line in Coconut source)

def hoist(  #252 (line in Coconut source)
    func: _coconut.typing.Callable[[Measure[Particles[_coconut_typevar_A_13]]], Measure[Particles[_coconut_typevar_A_13]]],  #253 (line in Coconut source)
    m: _coconut.typing.Union[PopulationT[_coconut_typevar_A_13], Measure[_coconut_typevar_A_13]]  #254 (line in Coconut source)
    ) -> PopulationT[_coconut_typevar_A_13]:  #255 (line in Coconut source)
    """
    hoist :: Monad n => (forall x. m x -> n x) -> PopulationT m a -> PopulationT n a
    """  #258 (line in Coconut source)
    return PopulationT(func(runPopulationT(m)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #252 (line in Coconut source)


__all__ = [  #262 (line in Coconut source)
    "Particles",  #263 (line in Coconut source)
    "PopulationT",  #264 (line in Coconut source)
    "runPopulationT",  #265 (line in Coconut source)
    "explicitPopulation",  #266 (line in Coconut source)
    "fromWeightedList",  #267 (line in Coconut source)
    "spawn",  #268 (line in Coconut source)
    "withParticles",  #269 (line in Coconut source)
    "systematic",  #270 (line in Coconut source)
    "resampleSystematic",  #271 (line in Coconut source)
    "stratified",  #272 (line in Coconut source)
    "resampleStratified",  #273 (line in Coconut source)
    "multinomial",  #274 (line in Coconut source)
    "resampleMultinomial",  #275 (line in Coconut source)
    "extractEvidence",  #276 (line in Coconut source)
    "pushEvidence",  #277 (line in Coconut source)
    "proper",  #278 (line in Coconut source)
    "collapse",  #279 (line in Coconut source)
    "evidence",  #280 (line in Coconut source)
    "popAvg",  #281 (line in Coconut source)
    "hoist"]  #282 (line in Coconut source)
