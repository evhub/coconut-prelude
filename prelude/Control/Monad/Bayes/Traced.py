#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41cc1694

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Control/Monad/Bayes/Traced.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Bayes.Traced: a model that remembers what it drew, so that one
of its numbers can be drawn again, for the Metropolis-Hastings algorithm.

    unIO(sampler(mh(1000, model)))    # though its first results depend on where it starts

In Haskell there are three versions (Basic, Static, and Dynamic) that keep the
model in different ways, and this one does what Static does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import bernoulli  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import random  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Class import uniformD  #16 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import At  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Done  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Lift  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Measure  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Score  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import Step  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import again  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import byChance  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import resume  #17 (line in Coconut source)
from prelude.Control.Monad.Bayes.Internal import start  #17 (line in Coconut source)
from prelude.Numeric.Log import Log  #29 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Trace(_coconut.typing.Tuple['_coconut.typing.Sequence[float]', '_coconut_typevar_A_0', 'Log'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('variables', 'output', 'probDensity')  #32 (line in Coconut source)
        def __new__(cls, variables: '_coconut.typing.Sequence[float]', output: '_coconut_typevar_A_0', probDensity: 'Log'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def variables(self) -> '_coconut.typing.Sequence[float]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def output(self) -> '_coconut_typevar_A_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def probDensity(self) -> 'Log':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Trace(_coconut.typing.NamedTuple("Trace", [("variables", '_coconut.typing.Sequence[float]'), ("output", '_coconut_typevar_A_0'), ("probDensity", 'Log')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Trace(_coconut_data_fields_Trace[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    data Trace a = Trace { variables :: [Double], output :: a, probDensity :: Log Double }
    -- a run of a model: the random numbers between 0 and 1 that everything it
    --  drew was made from, its result, and the product of its factors
    """  #37 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('variables', 'output', 'probDensity')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        variables: _coconut.typing.Sequence[float]  #32 (line in Coconut source)
        output: _coconut_typevar_A_0  #32 (line in Coconut source)
        probDensity: Log  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variables, output, probDensity,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Trace[_coconut_typevar_B_0]:  #38 (line in Coconut source)
        return Trace(self.variables, func(self.output), self.probDensity)  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Trace[_coconut_typevar_B_1]:  #41 (line in Coconut source)
        return Trace((), x, Log(0.0))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Trace[_coconut_typevar_B_2]]) -> Trace[_coconut_typevar_B_2]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(self.merge)(func(self.output))  #43 (line in Coconut source)


    def merge(self, other: Trace[_coconut_typevar_B_3]) -> Trace[_coconut_typevar_B_3]:  #45 (line in Coconut source)
        """What happens in this one and then in another, whose result it has."""  #46 (line in Coconut source)
        return Trace((*self.variables, *other.variables), other.output, self.probDensity * other.probDensity)  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variables', 'output', 'probDensity'))  #47 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_MHResult(_coconut.typing.Tuple['bool', 'Trace[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
        __match_args__ = ('success', 'trace')  #50 (line in Coconut source)
        def __new__(cls, success: 'bool', trace: 'Trace[_coconut_typevar_A_1]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def success(self) -> 'bool':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def trace(self) -> 'Trace[_coconut_typevar_A_1]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_MHResult(_coconut.typing.NamedTuple("MHResult", [("success", 'bool'), ("trace", 'Trace[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class MHResult(_coconut_data_fields_MHResult[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
    """
    data MHResult a = MHResult { success :: Bool, trace :: Trace a }
    -- a step of the algorithm, and whether it went somewhere else
    """  #54 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('success', 'trace')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        success: bool  #50 (line in Coconut source)
        trace: Trace[_coconut_typevar_A_1]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (success, trace,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('success', 'trace'))  #50 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def _replayed(scored: bool, us: T.Any, i: int, drawn: T.Any, weight: Log, step: Step) -> Measure[Trace[T.Any]]:  #57 (line in Coconut source)
    """
    Runs a model with the numbers in us, from the one at i on, and then with
    new ones. drawn is a linked list of those that have been used, last
    first. If it's scored, the model's factors are the result's too.
    """  #62 (line in Coconut source)
    while True:  #57 (line in Coconut source)
        _coconut_case_match_to_0 = step  #62 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #64 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
            x = _coconut_sentinel  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Done):  #64 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #64 (line in Coconut source)
                _coconut_case_match_check_0 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_0:  #64 (line in Coconut source)
            x = _coconut_match_set_name_x  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            return _coconut_tail_call_of(Measure.__pure__)(Trace(tuple(unfold(ident, drawn))[::-1], x, weight))  #65 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #66 (line in Coconut source)
                instruction = _coconut_sentinel  #66 (line in Coconut source)
                w = _coconut_sentinel  #66 (line in Coconut source)
                conts = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, At):  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #66 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut_match_temp_1[0]  #66 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1[0]  #66 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_1[1]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Score):  #66 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Score, 'Score', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_3[0]  #66 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_0:  #66 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #66 (line in Coconut source)
                w = _coconut_match_set_name_w  #66 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #66 (line in Coconut source)
            if _coconut_case_match_check_0 and not (scored):  #66 (line in Coconut source)
                _coconut_case_match_check_0 = False  #66 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    assert scored  #66 (line in Coconut source)
                return _coconut_tail_call_of(again)(instruction, conts, _coconut_partial(_replayed, scored, us, i, drawn, weight * w))  #67 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #68 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #68 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #68 (line in Coconut source)
                w = _coconut_sentinel  #68 (line in Coconut source)
                conts = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, At):  #68 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #68 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #68 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_4[1]  #68 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Score):  #68 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Score, 'Score', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #68 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_6[0]  #68 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_case_match_check_0:  #68 (line in Coconut source)
                w = _coconut_match_set_name_w  #68 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #68 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
                try:  #69 (line in Coconut source)
                    _coconut_tre_check_0 = _replayed is _coconut_recursive_func_0  #69 (line in Coconut source)
                except _coconut.NameError:  #69 (line in Coconut source)
                    _coconut_tre_check_0 = False  #69 (line in Coconut source)
                if _coconut_tre_check_0:  #69 (line in Coconut source)
                    (scored, us, i, drawn, weight, step,) = (scored, us, i, drawn, weight * w, resume((), conts),)  #69 (line in Coconut source)
                    continue  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    return _coconut_tail_call_of(_replayed)(scored, us, i, drawn, weight * w, resume((), conts))  #69 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
            if not TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, At)  #70 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #70 (line in Coconut source)
                    instruction = _coconut_sentinel  #70 (line in Coconut source)
                    conts = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, At):  #70 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_7[0]  #70 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_7[1]  #70 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Lift):  #70 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #70 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_case_match_check_0:  #70 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #70 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #70 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
                return _coconut_tail_call_of(again)(instruction, conts, _coconut_partial(_replayed, scored, us, i, drawn, weight))  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut_sentinel  #72 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_sentinel  #72 (line in Coconut source)
                    instruction = _coconut_sentinel  #72 (line in Coconut source)
                    conts = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, At):  #72 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_10[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_10[1]  #72 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_case_match_check_0:  #72 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #72 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #72 (line in Coconut source)
                if _coconut_case_match_check_0 and not (i < len(us)):  #72 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #72 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    assert i < len(us)  #72 (line in Coconut source)
                try:  #73 (line in Coconut source)
                    _coconut_tre_check_0 = _replayed is _coconut_recursive_func_0  #73 (line in Coconut source)
                except _coconut.NameError:  #73 (line in Coconut source)
                    _coconut_tre_check_0 = False  #73 (line in Coconut source)
                if _coconut_tre_check_0:  #73 (line in Coconut source)
                    (scored, us, i, drawn, weight, step,) = (scored, us, i + 1, (us[i], drawn), weight, resume(byChance(instruction, us[i]), conts),)  #73 (line in Coconut source)
                    continue  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    return _coconut_tail_call_of(_replayed)(scored, us, i + 1, (us[i], drawn), weight, resume(byChance(instruction, us[i]), conts))  #73 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_sentinel  #74 (line in Coconut source)
                instruction = _coconut_sentinel  #74 (line in Coconut source)
                conts = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, At):  #74 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #74 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut_match_temp_11[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut_match_temp_11[1]  #74 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0:  #74 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #74 (line in Coconut source)
                conts = _coconut_match_set_name_conts  #74 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
                return _coconut_tail_call_of(random.__bind__)(lambda u: (  #75 (line in Coconut source)
                    _replayed(scored, us, i, (u, drawn), weight, resume(byChance(instruction, u), conts))))  #76 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(At, 2)[0] or At):  #63 (line in Coconut source)
                    _coconut.match_already_handled()  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #63 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #63 (line in Coconut source)
                try: assert not _coconut.isinstance(step, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(At, 2)[0] or At))  #63 (line in Coconut source)
                finally: pass  #63 (line in Coconut source)
        return None  #57 (line in Coconut source)
_coconut_recursive_func_0 = _replayed  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replayed)  #57 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def replay(us: _coconut.typing.Sequence[float], m: Measure[_coconut_typevar_A_2]) -> Measure[Trace[_coconut_typevar_A_2]]:  #80 (line in Coconut source)
    """
    Runs a model with these random numbers (and new ones once they're used
    up), without its factors, which are in the trace.
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_replayed)(False, us, 0, None, Log(0.0), start(m))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replay)  #80 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields_TracedT(_coconut.typing.Tuple['Measure[_coconut_typevar_A_3]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #88 (line in Coconut source)
        __match_args__ = ('model', 'traceDist')  #88 (line in Coconut source)
        def __new__(cls, model: 'Measure[_coconut_typevar_A_3]', traceDist: 'T.Any'):  #88 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def model(self) -> 'Measure[_coconut_typevar_A_3]':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def traceDist(self) -> 'T.Any':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    class _coconut_data_fields_TracedT(_coconut.typing.NamedTuple("TracedT", [("model", 'Measure[_coconut_typevar_A_3]'), ("traceDist", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
class TracedT(_coconut_data_fields_TracedT[_coconut_typevar_A_3], Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #88 (line in Coconut source)
    """
    data TracedT m a = TracedT { model :: WeightedT (DensityT m) a, traceDist :: m (Trace a) }
    -- a model, with the distribution of its runs, which can be in another
    --  monad, such as PopulationT
    """  #93 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('model', 'traceDist')  #88 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        model: Measure[_coconut_typevar_A_3]  #88 (line in Coconut source)
        traceDist: T.Any  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (model, traceDist,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    @staticmethod  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> TracedT[_coconut_typevar_B_4]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(traced)(Measure.__pure__(x))  #95 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_5]) -> TracedT[_coconut_typevar_B_5]:  #97 (line in Coconut source)
        return TracedT(self.model.__fmap__(func), self.traceDist.__fmap__(lambda t: t.__fmap__(func)))  #98 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut.typing.Union[TracedT[_coconut_typevar_B_6], Measure[_coconut_typevar_B_6]]]) -> TracedT[_coconut_typevar_B_6]:  #100 (line in Coconut source)
        return TracedT(  #100 (line in Coconut source)
            self.model.__bind__(lambda x: traced(func(x)).model),  #101 (line in Coconut source)
            self.traceDist.__bind__(lambda t: traced(func(t.output)).traceDist.__fmap__(t.merge)))  #102 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __lift__(m: Measure[_coconut_typevar_B_7]) -> TracedT[_coconut_typevar_B_7]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(traced)(Measure(Lift(m)))  #106 (line in Coconut source)


    def __repr__(self) -> str:  #108 (line in Coconut source)
        return "<TracedT>"  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('model', 'traceDist'))  #108 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #111 (line in Coconut source)
    def traced(m: _coconut.typing.Union[TracedT[_coconut_typevar_A_4], Measure[_coconut_typevar_A_4]]) -> TracedT[_coconut_typevar_A_4]:  #111 (line in Coconut source)
        """A model as one that remembers what it draws."""  #111 (line in Coconut source)

        if _coconut.isinstance(m, TracedT):  #114 (line in Coconut source)
            _coconut_case_m_0 = m  #114 (line in Coconut source)
            return _coconut_case_m_0  #114 (line in Coconut source)
        return TracedT(m, _replayed(True, (), 0, None, Log(0.0), start(m)))  #115 (line in Coconut source)


else:  #111 (line in Coconut source)
    @_coconut_match_params('0 m')  #111 (line in Coconut source)
    def traced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """A model as one that remembers what it draws."""  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TracedT):  #114 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #114 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, TracedT, 'TracedT', 2)  #114 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                m = _coconut_match_set_name_m  #114 (line in Coconut source)

                return m  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #115 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_14  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                m = _coconut_match_set_name_m  #115 (line in Coconut source)

                return TracedT(m, _replayed(True, (), 0, None, Log(0.0), start(m)))  #115 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traced[A]:', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #118 (line in Coconut source)

def hoist(func: _coconut.typing.Callable[[T.Any], T.Any], m: _coconut.typing.Union[TracedT[_coconut_typevar_A_5], Measure[_coconut_typevar_A_5]]) -> TracedT[_coconut_typevar_A_5]:  #118 (line in Coconut source)
    """
    hoist :: (forall x. m x -> m x) -> TracedT m a -> TracedT m a
    """  #121 (line in Coconut source)
    _coconut_where_it_0 = traced(m)  #122 (line in Coconut source)


    return (TracedT(_coconut_where_it_0.model, func(_coconut_where_it_0.traceDist)))  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def marginal(m: _coconut.typing.Union[TracedT[T.Any], Measure[T.Any]]) -> T.Any:  #125 (line in Coconut source)
    """
    marginal :: Monad m => TracedT m a -> m a
    -- forgets what was drawn
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(traced(m).traceDist.__fmap__)(((lambda _coconut_obj: _coconut_obj.output) if TYPE_CHECKING else _coconut.operator.attrgetter("output")))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marginal)  #125 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #133 (line in Coconut source)

@do  #133 (line in Coconut source)
async def mhTransWithBool(m: Measure[_coconut_typevar_A_6], t: Trace[_coconut_typevar_A_6]) -> Measure[MHResult[_coconut_typevar_A_6]]:  #134 (line in Coconut source)
    """
    mhTransWithBool :: MonadDistribution m => WeightedT (DensityT m) a -> Trace a -> m (MHResult a)
    -- a step of the algorithm: draws one of the numbers again, and goes to
    --  what the model does then, or stays where it is, by how likely they are
    """  #139 (line in Coconut source)
    us, n = t.variables, len(t.variables)  #140 (line in Coconut source)
    if n == 0:  #141 (line in Coconut source)
# (there's nothing to draw again but what's lifted)
        return pure(MHResult(False, t))  #143 (line in Coconut source)
    i = await uniformD(range(n))  #144 (line in Coconut source)
    u = await random  #145 (line in Coconut source)
    other = await replay((*us[:i], u, *us[i + 1:]), m)  #146 (line in Coconut source)
# (whatever is possible is better than what isn't)
    ratio = other.probDensity * n / (t.probDensity * len(other.variables)) if t.probDensity else 1  #148 (line in Coconut source)
    accepted = await bernoulli(float(min(ratio, 1)))  #149 (line in Coconut source)
    return pure(MHResult(accepted, other if accepted else t))  #150 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(mhTransWithBool)  #133 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def mhTrans(m: Measure[_coconut_typevar_A_7], t: Trace[_coconut_typevar_A_7]) -> Measure[Trace[_coconut_typevar_A_7]]:  #153 (line in Coconut source)
    """
    mhTrans :: MonadDistribution m => WeightedT (DensityT m) a -> Trace a -> m (Trace a)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(mhTransWithBool(m, t).__fmap__)(((lambda _coconut_obj: _coconut_obj.trace) if TYPE_CHECKING else _coconut.operator.attrgetter("trace")))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mhTrans)  #153 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #160 (line in Coconut source)

def mhStep(m: _coconut.typing.Union[TracedT[_coconut_typevar_A_8], Measure[_coconut_typevar_A_8]]) -> TracedT[_coconut_typevar_A_8]:  #160 (line in Coconut source)
    """
    mhStep :: MonadDistribution m => TracedT m a -> TracedT m a
    -- a model whose runs have one more step of the algorithm
    """  #164 (line in Coconut source)
    _coconut_where_it_1 = traced(m)  #165 (line in Coconut source)


    return (TracedT(_coconut_where_it_1.model, _coconut_where_it_1.traceDist.__bind__(_coconut_partial(mhTrans, _coconut_where_it_1.model))))  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mhStep)  #160 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def mh(n: int, m: _coconut.typing.Union[TracedT[_coconut_typevar_A_9], Measure[_coconut_typevar_A_9]]) -> Measure[T.List[_coconut_typevar_A_9]]:  #168 (line in Coconut source)
    """
    mh :: MonadDistribution m => Int -> TracedT m a -> m [a]
    -- the results of n steps of the algorithm and of where it started, last first
    """  #172 (line in Coconut source)
    it = traced(m)  #173 (line in Coconut source)

    @_coconut_tco  #175 (line in Coconut source)
    def walk(k: int, done: T.Any) -> Measure[T.List[_coconut_typevar_A_9]]:  #175 (line in Coconut source)
        if k > 0:  #176 (line in Coconut source)
            return _coconut_tail_call_of(mhTrans(it.model, done[0]).__bind__)(lambda t: walk(k - 1, (t, done)))  #176 (line in Coconut source)
        return _coconut_tail_call_of(Measure.__pure__)([t.output for t in unfold(ident, done)])  #177 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(walk, None, lambda: {"int": lambda: int, "T": lambda: T, "Measure": lambda: Measure, "_coconut_typevar_A_9": lambda: _coconut_typevar_A_9})  #175 (line in Coconut source)


    return _coconut_tail_call_of(it.traceDist.__bind__)(lambda t: walk(n, (t, None)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mh)  #168 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def burnIn(n: int, m: Measure[T.List[_coconut_typevar_A_10]]) -> Measure[T.List[_coconut_typevar_A_10]]:  #183 (line in Coconut source)
    """
    burnIn :: Functor m => Int -> m [a] -> m [a]
    -- forgets the first n results, which are at the end
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(m.__fmap__)(lambda xs: xs[:max(len(xs) - n, 0)])  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(burnIn)  #183 (line in Coconut source)


__all__ = [  #191 (line in Coconut source)
    "Trace",  #192 (line in Coconut source)
    "MHResult",  #193 (line in Coconut source)
    "replay",  #194 (line in Coconut source)
    "TracedT",  #195 (line in Coconut source)
    "traced",  #196 (line in Coconut source)
    "hoist",  #197 (line in Coconut source)
    "marginal",  #198 (line in Coconut source)
    "mhTransWithBool",  #199 (line in Coconut source)
    "mhTrans",  #200 (line in Coconut source)
    "mhStep",  #201 (line in Coconut source)
    "mh",  #202 (line in Coconut source)
    "burnIn"]  #203 (line in Coconut source)
