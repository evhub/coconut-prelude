#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x433abba9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/Falsify/Internal/Shrinking.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Falsify.Internal.Shrinking: looking for the smallest counterexample.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Test.Falsify.Context import Context  #8 (line in Coconut source)
from prelude.Test.Falsify.Context import Execution  #8 (line in Coconut source)
from prelude.Test.Falsify.Context import Final  #8 (line in Coconut source)
from prelude.Test.Falsify.Context import Iteration  #8 (line in Coconut source)
from prelude.Test.Falsify.Context import Shrinking  #8 (line in Coconut source)
from prelude.Test.Falsify.Context import Static  #8 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import Gen  #11 (line in Coconut source)
from prelude.Test.Falsify.Internal.Generator import runGen  #11 (line in Coconut source)
from prelude.Test.Falsify.SampleTree import SampleTree  #12 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_ShrinkExplanation(_coconut.typing.Tuple['_coconut_typevar_P_0', '_coconut.typing.Sequence[_coconut_typevar_P_0]', 'Maybe[_coconut.typing.Sequence[_coconut_typevar_N_0]]', '_coconut_typevar_P_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_N_0]):  #15 (line in Coconut source)
        __match_args__ = ('initial', 'steps', 'rejected', 'final')  #15 (line in Coconut source)
        def __new__(cls, initial: '_coconut_typevar_P_0', steps: '_coconut.typing.Sequence[_coconut_typevar_P_0]', rejected: 'Maybe[_coconut.typing.Sequence[_coconut_typevar_N_0]]', final: '_coconut_typevar_P_0'):  #15 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def initial(self) -> '_coconut_typevar_P_0':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def steps(self) -> '_coconut.typing.Sequence[_coconut_typevar_P_0]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def rejected(self) -> 'Maybe[_coconut.typing.Sequence[_coconut_typevar_N_0]]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def final(self) -> '_coconut_typevar_P_0':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_ShrinkExplanation(_coconut.NamedTuple("ShrinkExplanation", [("initial", '_coconut_typevar_P_0'), ("steps", '_coconut.typing.Sequence[_coconut_typevar_P_0]'), ("rejected", 'Maybe[_coconut.typing.Sequence[_coconut_typevar_N_0]]'), ("final", '_coconut_typevar_P_0')]), _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_N_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class ShrinkExplanation(_coconut_data_fields_ShrinkExplanation[_coconut_typevar_P_0, _coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_P_0, _coconut_typevar_N_0]):  #15 (line in Coconut source)
    """
    data ShrinkExplanation p n = ShrinkExplanation {initial :: p, history :: ShrinkHistory p n}
    -- what a counterexample shrank to (Ps), step by step, and everything that
    --  the last one would have shrunk to next (Ns), which weren't
    --  counterexamples, unless it stopped because there had been too many
    --  steps; final is from running that last one again
    """  #22 (line in Coconut source)

    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('initial', 'steps', 'rejected', 'final')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        initial: _coconut_typevar_P_0  #15 (line in Coconut source)
        steps: _coconut.typing.Sequence[_coconut_typevar_P_0]  #15 (line in Coconut source)
        rejected: Maybe[_coconut.typing.Sequence[_coconut_typevar_N_0]]  #15 (line in Coconut source)
        final: _coconut_typevar_P_0  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (initial, steps, rejected, final,) = _coconut.data_field_getters(4)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @_coconut_tco  #24 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_N_0], _coconut_typevar_M_0]) -> ShrinkExplanation[_coconut_typevar_P_0, _coconut_typevar_M_0]:  #24 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #25 (line in Coconut source)


    def __bimap__(self, f: _coconut.typing.Callable[[_coconut_typevar_P_0], _coconut_typevar_Q_0], g: _coconut.typing.Callable[[_coconut_typevar_N_0], _coconut_typevar_M_1]) -> ShrinkExplanation[_coconut_typevar_Q_0, _coconut_typevar_M_1]:  #27 (line in Coconut source)
        return ShrinkExplanation(  #28 (line in Coconut source)
            f(self.initial),  #29 (line in Coconut source)
            [f(x) for x in self.steps],  #30 (line in Coconut source)
            self.rejected.__fmap__(lambda ns: [g(n) for n in ns]),  #31 (line in Coconut source)
            f(self.final))  #32 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('initial', 'steps', 'rejected', 'final'))  #28 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #36 (line in Coconut source)

def shrinkHistory(explanation: ShrinkExplanation[_coconut_typevar_P_1, T.Any]) -> T.List[_coconut_typevar_P_1]:  #36 (line in Coconut source)
    """
    shrinkHistory :: ShrinkExplanation p n -> NonEmpty p
    """  #39 (line in Coconut source)
    return [explanation.initial, *explanation.steps, explanation.final]  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkHistory)  #36 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #43 (line in Coconut source)

def shrinkOutcome(explanation: ShrinkExplanation[_coconut_typevar_P_2, _coconut_typevar_N_1]) -> (_coconut.typing.Tuple[_coconut_typevar_P_2, Maybe[_coconut.typing.Sequence[_coconut_typevar_N_1]]]):  #43 (line in Coconut source)
    """
    shrinkOutcome :: ShrinkExplanation p n -> (p, Maybe [n])
    """  #46 (line in Coconut source)
    return (explanation.final, explanation.rejected)  #47 (line in Coconut source)


#: type IsValidShrink p n = Either n p
#: -- a Right for a counterexample, and a Left for anything else
if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkOutcome)  #43 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    IsValidShrink = _coconut.TypeAliasType("IsValidShrink", 'Either[_coconut_typevar_N_2, _coconut_typevar_P_3]', type_params=(_coconut_typevar_P_3, _coconut_typevar_N_2,))  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    IsValidShrink = _coconut_type_alias('IsValidShrink', 'Either[_coconut_typevar_N_2, _coconut_typevar_P_3]', _coconut.globals(), None, None, (_coconut_typevar_P_3, _coconut_typevar_N_2,))  #52 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[T.Any], Maybe[T.List[T.Any]], SampleTree, int])')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[T.Any], Maybe[T.List[T.Any]], SampleTree, int])', _coconut.globals())  #54 (line in Coconut source)



_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #57 (line in Coconut source)

def shrinkFrom(  #57 (line in Coconut source)
    static: Static,  #58 (line in Coconut source)
    iteration: Iteration,  #59 (line in Coconut source)
    prop: _coconut.typing.Callable[[Context], Gen[IsValidShrink[_coconut_typevar_P_4, _coconut_typevar_N_3]]],  #60 (line in Coconut source)
    tree: SampleTree,  #61 (line in Coconut source)
    found: (_coconut.typing.Tuple[_coconut_typevar_P_4, _coconut.typing.Iterable[SampleTree]])  #62 (line in Coconut source)
    ) -> ShrinkExplanation[_coconut_typevar_P_4, _coconut_typevar_N_3]:  #63 (line in Coconut source)
    """
    shrinkFrom :: Static -> Iteration -> (Context -> Gen (IsValidShrink p n)) -> SampleTree -> (p, [SampleTree]) -> ShrinkExplanation p n
    -- from the tree that gave a counterexample, and what that could shrink to
    """  #67 (line in Coconut source)
    initial, smaller = found  #68 (line in Coconut source)
    steps, rejected, last, n = _shrink(  #69 (line in Coconut source)
        static,  #70 (line in Coconut source)
        lambda t, execution: runGen(prop(Context(static, iteration, execution)), t),  #71 (line in Coconut source)
        tree,  #72 (line in Coconut source)
        smaller)  #73 (line in Coconut source)
    final, _ = runGen(prop(Context(static, iteration, Final(n))), last)  #75 (line in Coconut source)
    _coconut_case_match_to_0 = final  #76 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #77 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #77 (line in Coconut source)
        p = _coconut.unmatched  #77 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #77 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #77 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #77 (line in Coconut source)
            _coconut_case_match_check_0 = True  #77 (line in Coconut source)
    if _coconut_case_match_check_0:  #77 (line in Coconut source)
        p = _coconut_match_set_name_p  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
        return ShrinkExplanation(initial, steps, rejected, p)  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #79 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                _coconut_case_match_check_0 = True  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
            raise ValueError(  #80 (line in Coconut source)
                "the property gave another result when it was run again, so it depends on more than what it generates")  #81 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #76 (line in Coconut source)
                _coconut.match_already_handled()  #76 (line in Coconut source)
            else:  #76 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #76 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #76 (line in Coconut source)
            assert not _coconut.isinstance(final, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkFrom)  #57 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _shrink(  #85 (line in Coconut source)
    static: Static,  #86 (line in Coconut source)
    run: _coconut.typing.Callable[[SampleTree, Execution], (_coconut.typing.Tuple[Either[T.Any, T.Any], _coconut.typing.Iterable[SampleTree]])],  #87 (line in Coconut source)
    tree: SampleTree,  #88 (line in Coconut source)
    smaller: _coconut.typing.Iterable[SampleTree],  #89 (line in Coconut source)
    steps: _coconut.typing.Sequence[T.Any]=()  #90 (line in Coconut source)
    ) -> _Found:  #91 (line in Coconut source)
    """
    Each counterexample on the way down, what the last one would have shrunk
    to, the tree that it's from, and how many there are.
    """  #95 (line in Coconut source)
    while True:  #85 (line in Coconut source)
        n = len(steps)  #96 (line in Coconut source)
        rejected, found = _first_valid(_coconut_complex_partial(run, {1: Shrinking(n)}, 2, ()), iter(smaller), [])  #97 (line in Coconut source)
        if found is None:  #98 (line in Coconut source)
            return (list(steps), Just(rejected), tree, n)  #99 (line in Coconut source)
        if maybe(False, (_coconut_left_section(_coconut.operator.ge, n)), static.maxShrinks):  #100 (line in Coconut source)
            return (list(steps), nothing, tree, n)  #101 (line in Coconut source)
        next_tree, p, next_smaller = found  #102 (line in Coconut source)
        try:  #103 (line in Coconut source)
            _coconut_tre_check_0 = _shrink is _coconut_recursive_func_0  #103 (line in Coconut source)
        except _coconut.NameError:  #103 (line in Coconut source)
            _coconut_tre_check_0 = False  #103 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #103 (line in Coconut source)
            (static, run, tree, smaller, steps,) = (static, run, next_tree, next_smaller, [*steps, p],)  #103 (line in Coconut source)
            continue  #103 (line in Coconut source)
        else:  #103 (line in Coconut source)
            return _coconut_tail_call_of(_shrink)(static, run, next_tree, next_smaller, [*steps, p])  #103 (line in Coconut source)
        return None  #85 (line in Coconut source)


_coconut_recursive_func_0 = _shrink  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink)  #85 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _first_valid(  #106 (line in Coconut source)
    run: _coconut.typing.Callable[[SampleTree], (_coconut.typing.Tuple[Either[T.Any, T.Any], _coconut.typing.Iterable[SampleTree]])],  #107 (line in Coconut source)
    trees: T.Iterator[SampleTree],  #108 (line in Coconut source)
    rejected: T.List[T.Any]) -> (  #109 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.Any], _coconut.typing.Optional[(_coconut.typing.Tuple[SampleTree, T.Any, _coconut.typing.Iterable[SampleTree]])]]):  #110 (line in Coconut source)
    """The first of the trees that gives a counterexample, and what the ones before it gave."""  #111 (line in Coconut source)
    while True:  #106 (line in Coconut source)
        tree: _coconut.typing.Optional[SampleTree] = next(trees, None)  #112 (line in Coconut source)
        if tree is None:  #113 (line in Coconut source)
            return (rejected, None)  #114 (line in Coconut source)
        result, smaller = run(tree)  #115 (line in Coconut source)
        _coconut_case_match_to_1 = result  #116 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #117 (line in Coconut source)
            _coconut_match_set_name_p = _coconut.unmatched  #117 (line in Coconut source)
            p = _coconut.unmatched  #117 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #117 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #117 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_2[0]  #117 (line in Coconut source)
                _coconut_case_match_check_1 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_1:  #117 (line in Coconut source)
            p = _coconut_match_set_name_p  #117 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #117 (line in Coconut source)
            return (rejected, (tree, p, smaller))  #118 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #119 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #119 (line in Coconut source)
                n = _coconut.unmatched  #119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #119 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #119 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #119 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_1:  #119 (line in Coconut source)
                n = _coconut_match_set_name_n  #119 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #119 (line in Coconut source)
                try:  #120 (line in Coconut source)
                    _coconut_tre_check_0 = _first_valid is _coconut_recursive_func_1  #120 (line in Coconut source)
                except _coconut.NameError:  #120 (line in Coconut source)
                    _coconut_tre_check_0 = False  #120 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #120 (line in Coconut source)
                    (run, trees, rejected,) = (run, trees, [*rejected, n],)  #120 (line in Coconut source)
                    continue  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    return _coconut_tail_call_of(_first_valid)(run, trees, [*rejected, n])  #120 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #116 (line in Coconut source)
                    _coconut.match_already_handled()  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #116 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #116 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #116 (line in Coconut source)
        return None  #106 (line in Coconut source)
_coconut_recursive_func_1 = _first_valid  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_valid)  #106 (line in Coconut source)


__all__ = [  #123 (line in Coconut source)
    "ShrinkExplanation",  #124 (line in Coconut source)
    "shrinkHistory",  #125 (line in Coconut source)
    "shrinkOutcome",  #126 (line in Coconut source)
    "IsValidShrink",  #127 (line in Coconut source)
    "shrinkFrom"]  #128 (line in Coconut source)
