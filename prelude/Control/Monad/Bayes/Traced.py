#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb0746142

# Compiled with Coconut version 3.4.0-post_dev144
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #50 (line in Coconut source)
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
    class _coconut_data_fields_Trace(_coconut.NamedTuple("Trace", [("variables", '_coconut.typing.Sequence[float]'), ("output", '_coconut_typevar_A_0'), ("probDensity", 'Log')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        variables: _coconut.typing.Sequence[float]  #32 (line in Coconut source)
        output: _coconut_typevar_A_0  #32 (line in Coconut source)
        probDensity: Log  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variables, output, probDensity,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __fmap__(  #39 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Trace[_coconut_typevar_B_0]:  #40 (line in Coconut source)
        return Trace(  #39 (line in Coconut source)
            self.variables, func(self.output), self.probDensity)  #40 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Trace[_coconut_typevar_B_1]:  #44 (line in Coconut source)
        return Trace((), x, Log(0.0))  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __bind__(self,  #46 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], Trace[_coconut_typevar_B_2]]) -> Trace[_coconut_typevar_B_2]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.merge)(  #46 (line in Coconut source)
            func(self.output))  #47 (line in Coconut source)


    def merge(self, other: Trace[_coconut_typevar_B_3]) -> Trace[_coconut_typevar_B_3]:  #50 (line in Coconut source)
        """What happens in this one and then in another, whose result it has."""  #51 (line in Coconut source)
        return Trace(  #52 (line in Coconut source)
            (*self.variables, *other.variables),  #53 (line in Coconut source)
            other.output,  #54 (line in Coconut source)
            self.probDensity * other.probDensity)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variables', 'output', 'probDensity'))  #52 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_MHResult(_coconut.typing.Tuple['bool', 'Trace[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #59 (line in Coconut source)
        __match_args__ = ('success', 'trace')  #59 (line in Coconut source)
        def __new__(cls, success: 'bool', trace: 'Trace[_coconut_typevar_A_1]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def success(self) -> 'bool':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def trace(self) -> 'Trace[_coconut_typevar_A_1]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_MHResult(_coconut.NamedTuple("MHResult", [("success", 'bool'), ("trace", 'Trace[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class MHResult(_coconut_data_fields_MHResult[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #59 (line in Coconut source)
    """
    data MHResult a = MHResult { success :: Bool, trace :: Trace a }
    -- a step of the algorithm, and whether it went somewhere else
    """  #63 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('success', 'trace')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        success: bool  #59 (line in Coconut source)
        trace: Trace[_coconut_typevar_A_1]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (success, trace,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('success', 'trace'))  #59 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def _replayed(  #66 (line in Coconut source)
    scored: bool,  #67 (line in Coconut source)
    us: T.Any,  #68 (line in Coconut source)
    i: int,  #69 (line in Coconut source)
    drawn: T.Any,  #70 (line in Coconut source)
    weight: Log,  #71 (line in Coconut source)
    step: Step  #72 (line in Coconut source)
    ) -> Measure[Trace[T.Any]]:  #73 (line in Coconut source)
    """
    Runs a model with the numbers in us, from the one at i on, and then with
    new ones. drawn is a linked list of those that have been used, last
    first. If it's scored, the model's factors are the result's too.
    """  #78 (line in Coconut source)
    while True:  #66 (line in Coconut source)
        _coconut_case_match_to_0 = step  #78 (line in Coconut source)
        if not TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #80 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #80 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #80 (line in Coconut source)
            x = _coconut.unmatched  #80 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #80 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2[0]  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
        if _coconut_case_match_check_0:  #80 (line in Coconut source)
            x = _coconut_match_set_name_x  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return _coconut_tail_call_of(Measure.__pure__)(Trace(tuple(unfold(ident, drawn))[::-1], x, weight))  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
            if not TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #82 (line in Coconut source)
                if TYPE_CHECKING:  #82 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #82 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #82 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #82 (line in Coconut source)
                    instruction = _coconut.unmatched  #82 (line in Coconut source)
                    w = _coconut.unmatched  #82 (line in Coconut source)
                    conts = _coconut.unmatched  #82 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #82 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_0[1]  #82 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Score if TYPE_CHECKING or _coconut_type(Score) is _coconut_type else _coconut_checkable(Score)):  #82 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, Score, 'Score', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_1[0]  #82 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_case_match_check_0:  #82 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #82 (line in Coconut source)
                    w = _coconut_match_set_name_w  #82 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #82 (line in Coconut source)
                if _coconut_case_match_check_0 and not (scored):  #82 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #82 (line in Coconut source)
                    if not TYPE_CHECKING:  #82 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))  #82 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
                if TYPE_CHECKING:  #82 (line in Coconut source)
                    assert (_coconut.isinstance(instruction, Score))  #82 (line in Coconut source)
                    assert scored  #82 (line in Coconut source)
                return _coconut_tail_call_of(again)(  #83 (line in Coconut source)
                    instruction, conts, _coconut_partial(_replayed, scored, us, i, drawn, weight * w))  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #86 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #86 (line in Coconut source)
                    w = _coconut.unmatched  #86 (line in Coconut source)
                    conts = _coconut.unmatched  #86 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #86 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_4[1]  #86 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_5 or _coconut.isinstance(_coconut_match_temp_5, Score if TYPE_CHECKING or _coconut_type(Score) is _coconut_type else _coconut_checkable(Score))):  #86 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Score, 'Score', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_5 else _coconut_match_temp_5  # type: _coconut_matched_fields  #86 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #86 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_6[0]  #86 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_case_match_check_0:  #86 (line in Coconut source)
                    w = _coconut_match_set_name_w  #86 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #86 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
                try:  #87 (line in Coconut source)
                    _coconut_tre_check_0 = _replayed is _coconut_recursive_func_0  #87 (line in Coconut source)
                except _coconut.NameError:  #87 (line in Coconut source)
                    _coconut_tre_check_0 = False  #87 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #87 (line in Coconut source)
                    (scored, us, i, drawn, weight, step,) = (scored, us, i, drawn, weight * w, resume((), conts),)  #87 (line in Coconut source)
                    continue  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    return _coconut_tail_call_of(_replayed)(scored, us, i, drawn, weight * w, resume((), conts))  #87 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    w = conts = _coconut_sentinel  #88 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #88 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #88 (line in Coconut source)
                    instruction = _coconut.unmatched  #88 (line in Coconut source)
                    conts = _coconut.unmatched  #88 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #88 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_7[0]  #88 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_7[1]  #88 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Lift if TYPE_CHECKING or _coconut_type(Lift) is _coconut_type else _coconut_checkable(Lift)):  #88 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Lift, 'Lift', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #88 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_case_match_check_0:  #88 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #88 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #88 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    assert _coconut.isinstance(instruction, Lift)  #88 (line in Coconut source)
                return _coconut_tail_call_of(again)(instruction, conts, _coconut_partial(_replayed, scored, us, i, drawn, weight))  #89 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    instruction = conts = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #90 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #90 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #90 (line in Coconut source)
                    instruction = _coconut.unmatched  #90 (line in Coconut source)
                    conts = _coconut.unmatched  #90 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #90 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_10[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_10[1]  #90 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_case_match_check_0:  #90 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #90 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #90 (line in Coconut source)
                if _coconut_case_match_check_0 and not (i < len(us)):  #90 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #90 (line in Coconut source)
                    if not TYPE_CHECKING:  #90 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))  #90 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    assert i < len(us)  #90 (line in Coconut source)
                try:  #91 (line in Coconut source)
                    _coconut_tre_check_0 = _replayed is _coconut_recursive_func_0  #91 (line in Coconut source)
                except _coconut.NameError:  #91 (line in Coconut source)
                    _coconut_tre_check_0 = False  #91 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #91 (line in Coconut source)
                    (scored, us, i, drawn, weight, step,) = (  #91 (line in Coconut source)
                        scored,  #92 (line in Coconut source)
                        us,  #93 (line in Coconut source)
                        i + 1,  #94 (line in Coconut source)
                        (us[i], drawn),  #95 (line in Coconut source)
                        weight,  #96 (line in Coconut source)
                        resume(byChance(instruction, us[i]), conts),)  #97 (line in Coconut source)
                    continue  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    return _coconut_tail_call_of(_replayed)(  #91 (line in Coconut source)
                        scored,  #92 (line in Coconut source)
                        us,  #93 (line in Coconut source)
                        i + 1,  #94 (line in Coconut source)
                        (us[i], drawn),  #95 (line in Coconut source)
                        weight,  #96 (line in Coconut source)
                        resume(byChance(instruction, us[i]), conts))  #97 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    instruction = conts = _coconut_sentinel  #99 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
                    _coconut_match_set_name_instruction = _coconut.unmatched  #99 (line in Coconut source)
                    _coconut_match_set_name_conts = _coconut.unmatched  #99 (line in Coconut source)
                    instruction = _coconut.unmatched  #99 (line in Coconut source)
                    conts = _coconut.unmatched  #99 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, At if TYPE_CHECKING or _coconut_type(At) is _coconut_type else _coconut_checkable(At))):  #99 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, At, 'At', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #99 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_11[0]  #99 (line in Coconut source)
                        _coconut_match_set_name_conts = _coconut_match_temp_11[1]  #99 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_case_match_check_0:  #99 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #99 (line in Coconut source)
                    conts = _coconut_match_set_name_conts  #99 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
                return _coconut_tail_call_of(random.__bind__)(lambda u: (  #100 (line in Coconut source)
                    _replayed(  #101 (line in Coconut source)
                        scored,  #102 (line in Coconut source)
                        us,  #103 (line in Coconut source)
                        i,  #104 (line in Coconut source)
                        (u, drawn),  #105 (line in Coconut source)
                        weight,  #106 (line in Coconut source)
                        resume(byChance(instruction, u), conts))))  #107 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                instruction = conts = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 1)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(At, 2)[0] or At):  #79 (line in Coconut source)
                    _coconut.match_already_handled()  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #79 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #79 (line in Coconut source)
                assert not _coconut.isinstance(step, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(At, 2)[0] or At))  #79 (line in Coconut source)
        return None  #66 (line in Coconut source)
_coconut_recursive_func_0 = _replayed  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replayed)  #66 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def replay(us: _coconut.typing.Sequence[float], m: Measure[_coconut_typevar_A_2]) -> Measure[Trace[_coconut_typevar_A_2]]:  #112 (line in Coconut source)
    """
    Runs a model with these random numbers (and new ones once they're used
    up), without its factors, which are in the trace.
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_replayed)(False, us, 0, None, Log(0.0), start(m))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replay)  #112 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #140 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    class _coconut_data_fields_TracedT(_coconut.typing.Tuple['Measure[_coconut_typevar_A_3]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #120 (line in Coconut source)
        __match_args__ = ('model', 'traceDist')  #120 (line in Coconut source)
        def __new__(cls, model: 'Measure[_coconut_typevar_A_3]', traceDist: 'T.Any'):  #120 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def model(self) -> 'Measure[_coconut_typevar_A_3]':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
        @_coconut.property  #120 (line in Coconut source)
        def traceDist(self) -> 'T.Any':  #120 (line in Coconut source)
            raise _coconut.NotImplementedError()  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    class _coconut_data_fields_TracedT(_coconut.NamedTuple("TracedT", [("model", 'Measure[_coconut_typevar_A_3]'), ("traceDist", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #120 (line in Coconut source)
        __slots__ = ()  #120 (line in Coconut source)
class TracedT(_coconut_data_fields_TracedT[_coconut_typevar_A_3], Monadic[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #120 (line in Coconut source)
    """
    data TracedT m a = TracedT { model :: WeightedT (DensityT m) a, traceDist :: m (Trace a) }
    -- a model, with the distribution of its runs, which can be in another
    --  monad, such as PopulationT
    """  #125 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('model', 'traceDist')  #120 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        model: Measure[_coconut_typevar_A_3]  #120 (line in Coconut source)
        traceDist: T.Any  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (model, traceDist,) = _coconut.data_field_getters(2)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #120 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #120 (line in Coconut source)
        __iter_getitem__ = None  #120 (line in Coconut source)

    @staticmethod  #126 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> TracedT[_coconut_typevar_B_4]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(traced)(Measure.__pure__(x))  #127 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_5]) -> TracedT[_coconut_typevar_B_5]:  #129 (line in Coconut source)
        return TracedT(  #130 (line in Coconut source)
            self.model.__fmap__(func), self.traceDist.__fmap__(lambda t: t.__fmap__(func)))  #131 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut.typing.Union[TracedT[_coconut_typevar_B_6], Measure[_coconut_typevar_B_6]]]) -> TracedT[_coconut_typevar_B_6]:  #134 (line in Coconut source)
        return TracedT(  #134 (line in Coconut source)
            self.model.__bind__(lambda x: traced(func(x)).model),  #135 (line in Coconut source)
            self.traceDist.__bind__(lambda t: traced(func(t.output)).traceDist.__fmap__(t.merge)))  #136 (line in Coconut source)


    @staticmethod  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def __lift__(m: Measure[_coconut_typevar_B_7]) -> TracedT[_coconut_typevar_B_7]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(traced)(Measure(Lift(m)))  #140 (line in Coconut source)


    def __repr__(self) -> str:  #142 (line in Coconut source)
        return "<TracedT>"  #142 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('model', 'traceDist'))  #142 (line in Coconut source)

if TYPE_CHECKING:  #145 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #145 (line in Coconut source)
    def traced(m: _coconut.typing.Union[TracedT[_coconut_typevar_A_4], Measure[_coconut_typevar_A_4]]) -> TracedT[_coconut_typevar_A_4]:  #145 (line in Coconut source)
        """A model as one that remembers what it draws."""  #145 (line in Coconut source)

        if _coconut.isinstance(m, TracedT):  #148 (line in Coconut source)
            _coconut_case_m_0 = m  #148 (line in Coconut source)
            return _coconut_case_m_0  #148 (line in Coconut source)
        return TracedT(m, _replayed(True, (), 0, None, Log(0.0), start(m)))  #149 (line in Coconut source)


else:  #145 (line in Coconut source)
    @_coconut_match_params('0 m')  #145 (line in Coconut source)
    def traced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """A model as one that remembers what it draws."""  #145 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TracedT):  #148 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_12  #148 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, TracedT, 'TracedT', 2)  #148 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                m = _coconut_match_set_name_m  #148 (line in Coconut source)

                return m  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #149 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_14  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                m = _coconut_match_set_name_m  #149 (line in Coconut source)

                return TracedT(m, _replayed(True, (), 0, None, Log(0.0), start(m)))  #149 (line in Coconut source)



        if _coconut_match_check_0 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traced[A]', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #152 (line in Coconut source)

def hoist(func: _coconut.typing.Callable[[T.Any], T.Any], m: _coconut.typing.Union[TracedT[_coconut_typevar_A_5], Measure[_coconut_typevar_A_5]]) -> TracedT[_coconut_typevar_A_5]:  #152 (line in Coconut source)
    """
    hoist :: (forall x. m x -> m x) -> TracedT m a -> TracedT m a
    """  #155 (line in Coconut source)
    _coconut_where_it_0 = traced(m)  #156 (line in Coconut source)


    return (TracedT(_coconut_where_it_0.model, func(_coconut_where_it_0.traceDist)))  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def marginal(m: _coconut.typing.Union[TracedT[T.Any], Measure[T.Any]]) -> T.Any:  #159 (line in Coconut source)
    """
    marginal :: Monad m => TracedT m a -> m a
    -- forgets what was drawn
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(traced(m).traceDist.__fmap__)(((lambda _coconut_obj: _coconut_obj.output) if TYPE_CHECKING else _coconut.operator.attrgetter("output")))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marginal)  #159 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #168 (line in Coconut source)

@do  #167 (line in Coconut source)
@_coconut_lazy_annotated  #168 (line in Coconut source)
async def mhTransWithBool(m: Measure[_coconut_typevar_A_6], t: Trace[_coconut_typevar_A_6]) -> Measure[MHResult[_coconut_typevar_A_6]]:  #168 (line in Coconut source)
    """
    mhTransWithBool :: MonadDistribution m => WeightedT (DensityT m) a -> Trace a -> m (MHResult a)
    -- a step of the algorithm: draws one of the numbers again, and goes to
    --  what the model does then, or stays where it is, by how likely they are
    """  #173 (line in Coconut source)
    us, n = t.variables, len(t.variables)  #174 (line in Coconut source)
    if n == 0:  #175 (line in Coconut source)
        # (there's nothing to draw again but what's lifted)
        return pure(MHResult(False, t))  #177 (line in Coconut source)
    i = await uniformD(range(n))  #178 (line in Coconut source)
    u = await random  #179 (line in Coconut source)
    other = await replay((*us[:i], u, *us[i + 1:]), m)  #180 (line in Coconut source)
    # (whatever is possible is better than what isn't)
    ratio = (  #182 (line in Coconut source)
        other.probDensity * n / (t.probDensity * len(other.variables))  #183 (line in Coconut source)
        if t.probDensity  #184 (line in Coconut source)
        else 1)  #185 (line in Coconut source)
    accepted = await bernoulli(float(min(ratio, 1)))  #187 (line in Coconut source)
    return pure(MHResult(accepted, other if accepted else t))  #188 (line in Coconut source)



_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def mhTrans(m: Measure[_coconut_typevar_A_7], t: Trace[_coconut_typevar_A_7]) -> Measure[Trace[_coconut_typevar_A_7]]:  #191 (line in Coconut source)
    """
    mhTrans :: MonadDistribution m => WeightedT (DensityT m) a -> Trace a -> m (Trace a)
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(mhTransWithBool(m, t).__fmap__)(((lambda _coconut_obj: _coconut_obj.trace) if TYPE_CHECKING else _coconut.operator.attrgetter("trace")))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mhTrans)  #191 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #198 (line in Coconut source)

def mhStep(m: _coconut.typing.Union[TracedT[_coconut_typevar_A_8], Measure[_coconut_typevar_A_8]]) -> TracedT[_coconut_typevar_A_8]:  #198 (line in Coconut source)
    """
    mhStep :: MonadDistribution m => TracedT m a -> TracedT m a
    -- a model whose runs have one more step of the algorithm
    """  #202 (line in Coconut source)
    _coconut_where_it_1 = traced(m)  #203 (line in Coconut source)


    return (TracedT(_coconut_where_it_1.model, _coconut_where_it_1.traceDist.__bind__(_coconut_partial(mhTrans, _coconut_where_it_1.model))))  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mhStep)  #198 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def mh(n: int, m: _coconut.typing.Union[TracedT[_coconut_typevar_A_9], Measure[_coconut_typevar_A_9]]) -> Measure[T.List[_coconut_typevar_A_9]]:  #206 (line in Coconut source)
    """
    mh :: MonadDistribution m => Int -> TracedT m a -> m [a]
    -- the results of n steps of the algorithm and of where it started, last first
    """  #210 (line in Coconut source)
    it = traced(m)  #211 (line in Coconut source)

    @_coconut_tco  #213 (line in Coconut source)
    def walk(k: int, done: T.Any) -> Measure[T.List[_coconut_typevar_A_9]]:  #213 (line in Coconut source)
        if k > 0:  #214 (line in Coconut source)
            return _coconut_tail_call_of(mhTrans(it.model, done[0]).__bind__)(lambda t: walk(k - 1, (t, done)))  #214 (line in Coconut source)
        return _coconut_tail_call_of(Measure.__pure__)([t.output for t in unfold(ident, done)])  #215 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(walk, None, lambda: {"int": lambda: int, "T": lambda: T, "Measure": lambda: Measure, "_coconut_typevar_A_9": lambda: _coconut_typevar_A_9})  #213 (line in Coconut source)


    return _coconut_tail_call_of(it.traceDist.__bind__)(lambda t: walk(n, (t, None)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mh)  #206 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def burnIn(n: int, m: Measure[T.List[_coconut_typevar_A_10]]) -> Measure[T.List[_coconut_typevar_A_10]]:  #221 (line in Coconut source)
    """
    burnIn :: Functor m => Int -> m [a] -> m [a]
    -- forgets the first n results, which are at the end
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(m.__fmap__)(lambda xs: xs[:max(len(xs) - n, 0)])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(burnIn)  #221 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "Trace",  #230 (line in Coconut source)
    "MHResult",  #231 (line in Coconut source)
    "replay",  #232 (line in Coconut source)
    "TracedT",  #233 (line in Coconut source)
    "traced",  #234 (line in Coconut source)
    "hoist",  #235 (line in Coconut source)
    "marginal",  #236 (line in Coconut source)
    "mhTransWithBool",  #237 (line in Coconut source)
    "mhTrans",  #238 (line in Coconut source)
    "mhStep",  #239 (line in Coconut source)
    "mh",  #240 (line in Coconut source)
    "burnIn"]  #241 (line in Coconut source)
