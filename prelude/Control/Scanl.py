#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7123d84

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/Control/Scanl.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Scanl (the foldl package): scans as values. A Scan turns each element
into a result with the help of a state, so it's a fold that gives as many
results as there were elements; they combine in the same ways as folds do.

    import prelude.Control.Scanl as SL
    running = SL.postscan(L.sum / L.length)      # a running average
    SL.scan(running, [1, 2, 6]) == [1, 1.5, 3]

Scans also compose: scan2 .. scan1 (and Control.Arrow's functions) gives each
of scan1's results to scan2. A ScanM is a Scan whose steps are actions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.arithmetic import LiftedNum  #16 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import liftA2  #17 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #18 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #18 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #18 (line in Coconut source)
from prelude.Control.Foldl import Fold  #19 (line in Coconut source)
from prelude.Control.Foldl import _identity  #19 (line in Coconut source)
from prelude.Control.Monad.State import State  #20 (line in Coconut source)
from prelude.Control.Monad.State import state  #20 (line in Coconut source)
from prelude.Control.Monad.State import runState  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #21 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    def _combined(fx: (_coconut.typing.Tuple[T.Any, T.Any]), ay: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]):  #24 (line in Coconut source)
        """(f, x) and (a, y) into (f(a), (x, y)), for scans that run side by side."""  #24 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
            if _coconut.isinstance(fx, _coconut.tuple) and _coconut.len(fx) == 2:  #24 (line in Coconut source)
                if _coconut.isinstance(ay, _coconut.tuple) and _coconut.len(ay) == 2:  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(ay, ay if not _coconut.isinstance(ay, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(fx, fx if not _coconut.isinstance(fx, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)
        _coconut_case_item_0 = fx  #27 (line in Coconut source)
        _coconut_case_item_1 = ay  #27 (line in Coconut source)
        if _coconut.bool():  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #27 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #27 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #27 (line in Coconut source)
            f = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            x = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            a = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            y = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
            return (f(a), (x, y))  #27 (line in Coconut source)


        raise _coconut.NotImplementedError  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    @_coconut_match_params('2 fx, ay', {"fx": '(_coconut.typing.Tuple[T.Any, T.Any])', "ay": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": '(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])])'})  #24 (line in Coconut source)
    def _combined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        """(f, x) and (a, y) into (f(a), (x, y)), for scans that run side by side."""  #24 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        if not _coconut_match_check_0:  #27 (line in Coconut source)
            if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #27 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #27 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_0[0]  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #27 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #27 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[1]  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                f = _coconut_match_set_name_f  #27 (line in Coconut source)
                x = _coconut_match_set_name_x  #27 (line in Coconut source)
                a = _coconut_match_set_name_a  #27 (line in Coconut source)
                y = _coconut_match_set_name_y  #27 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #27 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _combined:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)

                return (f(a), (x, y))  #27 (line in Coconut source)



        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _combined:', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Scan(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __match_args__ = ('step', 'begin')  #30 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]', begin: 'T.Any'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def begin(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Scan(_coconut.typing.NamedTuple("Scan", [("step", '_coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]'), ("begin", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Scan(_coconut_data_fields_Scan[_coconut_typevar_A_0, _coconut_typevar_B_0], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data Scan a b = forall x. Scan (a -> State x b) x
    -- what to do with each element, and the initial state
    """  #34 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('step', 'begin')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_0], State[T.Any, _coconut_typevar_B_0]]  #30 (line in Coconut source)
        begin: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    def __fmap__(  #36 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Scan[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #37 (line in Coconut source)
        return Scan(  #36 (line in Coconut source)
            _coconut_base_compose(self.step, (_coconut_partial(fmap, func), 0, False)), self.begin)  #37 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: T.Any) -> Scan[T.Any, T.Any]:  #41 (line in Coconut source)
        return Scan(lambda _: State.__pure__(x), ())  #41 (line in Coconut source)


    def __ap__(self, other: Scan[_coconut_typevar_A_0, T.Any]) -> Scan[_coconut_typevar_A_0, T.Any]:  #43 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #44 (line in Coconut source)
            else:  #43 (line in Coconut source)
                try: a = _coconut_lambda_locals_0['a'] if 'a' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #43 (line in Coconut source)
                except _coconut.NameError: pass  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_combined(runState(self.step(a), x), runState(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #44 (line in Coconut source)
            else:  #43 (line in Coconut source)
                @_coconut_tco  #43 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #43 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
                    _coconut_match_check_1 = False  #43 (line in Coconut source)
                    if TYPE_CHECKING:  #43 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #43 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #43 (line in Coconut source)
                        x = _coconut_sentinel  #43 (line in Coconut source)
                        y = _coconut_sentinel  #43 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #43 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #43 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_2[1]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                    if _coconut_match_check_1:  #43 (line in Coconut source)
                        x = _coconut_match_set_name_x  #43 (line in Coconut source)
                        y = _coconut_match_set_name_y  #43 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #43 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'a => state(def ((x, y)) => _combined(runState(self.step(a), x), runState(other.step(a), y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #43 (line in Coconut source)
                        raise _coconut_FunctionMatchError('a => state(def ((x, y)) => _combined(runState(self.step(a), x), runState(other.step(a), y))),', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)
                    return _coconut_tail_call_of(_combined)(runState(self.step(a), x), runState(other.step(a), y))  #44 (line in Coconut source)

            return _coconut_lambda_0  #43 (line in Coconut source)
        return Scan(  #43 (line in Coconut source)
            lambda a: state(((lambda _coconut_lambda_arg_0: ([(_combined(runState(self.step(a), x), runState(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))),  #44 (line in Coconut source)
            (self.begin, other.begin))  #45 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __mappend__(self, other: Scan[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Scan[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def __mempty__() -> Scan[T.Any, T.Any]:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Scan.__pure__)(mempty)  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __dimap__(  #53 (line in Coconut source)
        self,  #54 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #55 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #56 (line in Coconut source)
        ) -> Scan[T.Any, T.Any]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Scan[T.Any, T.Any]:  #60 (line in Coconut source)
        return Scan(  #60 (line in Coconut source)
            _coconut_base_compose(func, (State.__pure__, 0, False)), ())  #61 (line in Coconut source)


    def __andThen__(self, other: Scan[_coconut_typevar_B_0, T.Any]) -> Scan[_coconut_typevar_A_0, T.Any]:  #64 (line in Coconut source)
        def step(a: _coconut_typevar_A_0, xy: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #65 (line in Coconut source)
            x, y = xy  #66 (line in Coconut source)
            b, new_x = runState(self.step(a), x)  #67 (line in Coconut source)
            c, new_y = runState(other.step(b), y)  #68 (line in Coconut source)
            return (c, (new_x, new_y))  #69 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut_typevar_A_0": lambda: _coconut_typevar_A_0, "_coconut": lambda: _coconut, "T": lambda: T})  #65 (line in Coconut source)


        return Scan(lambda a: state(_coconut_partial(step, a)), (self.begin, other.begin))  #71 (line in Coconut source)


    def __first__(self) -> Scan[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
        else:  #74 (line in Coconut source)
            @_coconut_tco  #74 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #74 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
                _coconut_match_check_2 = False  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #74 (line in Coconut source)
                    a = _coconut_sentinel  #74 (line in Coconut source)
                    c = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #74 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_3[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)
                if _coconut_match_check_2:  #74 (line in Coconut source)
                    a = _coconut_match_set_name_a  #74 (line in Coconut source)
                    c = _coconut_match_set_name_c  #74 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #74 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Scan((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
                if _coconut_match_check_2 is False:  #74 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Scan((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda b: (b, c), self.step(a))  #74 (line in Coconut source)

        return Scan((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), self.begin)  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin'))  #74 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_ScanM(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #77 (line in Coconut source)
        __match_args__ = ('step', 'begin')  #77 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]', begin: 'T.Any'):  #77 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def begin(self) -> 'T.Any':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_ScanM(_coconut.typing.NamedTuple("ScanM", [("step", '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]'), ("begin", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class ScanM(_coconut_data_fields_ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #77 (line in Coconut source)
    """
    data ScanM m a b = forall x. ScanM (a -> StateT x m b) (m x)
    """  #80 (line in Coconut source)

    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('step', 'begin')  #77 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]  #77 (line in Coconut source)
        begin: T.Any  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

    def __fmap__(  #82 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_1]) -> ScanM[_coconut_typevar_A_1, _coconut_typevar_C_1]:  #83 (line in Coconut source)
        return ScanM(  #82 (line in Coconut source)
            _coconut_base_compose(self.step, (_coconut_partial(fmap, func), 0, False)), self.begin)  #83 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    def __pure__(x: T.Any) -> ScanM[T.Any, T.Any]:  #87 (line in Coconut source)
        return ScanM(  #87 (line in Coconut source)
            lambda _: StateT.__pure__(x), pure(()))  #88 (line in Coconut source)


    def __ap__(self, other: ScanM[_coconut_typevar_A_1, T.Any]) -> ScanM[_coconut_typevar_A_1, T.Any]:  #91 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #92 (line in Coconut source)
            else:  #91 (line in Coconut source)
                try: a = _coconut_lambda_locals_1['a'] if 'a' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #91 (line in Coconut source)
                except _coconut.NameError: pass  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #92 (line in Coconut source)
            else:  #91 (line in Coconut source)
                @_coconut_tco  #91 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #91 (line in Coconut source)
                def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
                    _coconut_match_check_3 = False  #91 (line in Coconut source)
                    if TYPE_CHECKING:  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #91 (line in Coconut source)
                        x = _coconut_sentinel  #91 (line in Coconut source)
                        y = _coconut_sentinel  #91 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #91 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #91 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #91 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #91 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #91 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_4[1]  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_3 = True  #91 (line in Coconut source)
                    if _coconut_match_check_3:  #91 (line in Coconut source)
                        x = _coconut_match_set_name_x  #91 (line in Coconut source)
                        y = _coconut_match_set_name_y  #91 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #91 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'a => StateT(def ((x, y)) => liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
                    if _coconut_match_check_3 is False:  #91 (line in Coconut source)
                        raise _coconut_FunctionMatchError('a => StateT(def ((x, y)) => liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))),', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)
                    return _coconut_tail_call_of(liftA2)(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))  #92 (line in Coconut source)

            return _coconut_lambda_2  #91 (line in Coconut source)
        return ScanM(  #91 (line in Coconut source)
            lambda a: StateT(((lambda _coconut_lambda_arg_0: ([(liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))),  #92 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin))  #93 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __mappend__(self, other: ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #96 (line in Coconut source)
            mappend, self, other)  #97 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __mempty__() -> ScanM[T.Any, T.Any]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(ScanM.__pure__)(mempty)  #101 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #103 (line in Coconut source)
        return ScanM(_coconut_base_compose(f, (self.step, 0, False), (_coconut_partial(fmap, g), 0, False)), self.begin)  #104 (line in Coconut source)


    @staticmethod  #106 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #107 (line in Coconut source)
        return ScanM(  #107 (line in Coconut source)
            _coconut_base_compose(func, (StateT.__pure__, 0, False)), pure(()))  #108 (line in Coconut source)


    def __andThen__(self, other: ScanM[_coconut_typevar_B_1, T.Any]) -> ScanM[_coconut_typevar_A_1, T.Any]:  #111 (line in Coconut source)
        @_coconut_tco  #112 (line in Coconut source)
        def step(a: _coconut_typevar_A_1, xy: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #112 (line in Coconut source)
            @_coconut_tco  #113 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #113 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
                _coconut_match_check_4 = False  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #113 (line in Coconut source)
                    b = _coconut_sentinel  #113 (line in Coconut source)
                    x = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #113 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #113 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #113 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_4 = True  #113 (line in Coconut source)
                if _coconut_match_check_4:  #113 (line in Coconut source)
                    b = _coconut_match_set_name_b  #113 (line in Coconut source)
                    x = _coconut_match_set_name_x  #113 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runStateT(self.step(a), xy[0]) `bind` (def ((b, x)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                if _coconut_match_check_4 is False:  #113 (line in Coconut source)
                    raise _coconut_FunctionMatchError('runStateT(self.step(a), xy[0]) `bind` (def ((b, x)) => (', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                if TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((c, (x, y))) for [c, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #114 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #113 (line in Coconut source)
                    def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
                        _coconut_match_check_5 = False  #113 (line in Coconut source)
                        if TYPE_CHECKING:  #113 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_sentinel  #113 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #113 (line in Coconut source)
                            c = _coconut_sentinel  #113 (line in Coconut source)
                            y = _coconut_sentinel  #113 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #113 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #113 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_args[0]  #113 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #113 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_6[0]  #113 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_6[1]  #113 (line in Coconut source)
                                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                    _coconut_match_check_5 = True  #113 (line in Coconut source)
                        if _coconut_match_check_5:  #113 (line in Coconut source)
                            c = _coconut_match_set_name_c  #113 (line in Coconut source)
                            y = _coconut_match_set_name_y  #113 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #113 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runStateT(other.step(b), xy[1]) |> fmap$(def ((c, y)) => (c, (x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)
                        if _coconut_match_check_5 is False:  #113 (line in Coconut source)
                            raise _coconut_FunctionMatchError('runStateT(other.step(b), xy[1]) |> fmap$(def ((c, y)) => (c, (x, y)))', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
                        return (c, (x, y))  #114 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((c, (x, y))) for [c, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), runStateT(other.step(b), xy[1]))  #114 (line in Coconut source)

            return _coconut_tail_call_of((bind))(runStateT(self.step(a), xy[0]), (_coconut_lambda_3))  #113 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "_coconut": lambda: _coconut, "T": lambda: T})  #112 (line in Coconut source)


        return ScanM(lambda a: StateT(_coconut_partial(step, a)), liftA2((_coconut_comma_op), self.begin, other.begin))  #117 (line in Coconut source)


    def __first__(self) -> ScanM[(_coconut.typing.Tuple[_coconut_typevar_A_1, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #120 (line in Coconut source)
        else:  #120 (line in Coconut source)
            @_coconut_tco  #120 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #120 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
                _coconut_match_check_6 = False  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #120 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #120 (line in Coconut source)
                    a = _coconut_sentinel  #120 (line in Coconut source)
                    c = _coconut_sentinel  #120 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #120 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #120 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
                if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #120 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #120 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_7[1]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_6 = True  #120 (line in Coconut source)
                if _coconut_match_check_6:  #120 (line in Coconut source)
                    a = _coconut_match_set_name_a  #120 (line in Coconut source)
                    c = _coconut_match_set_name_c  #120 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'ScanM((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
                if _coconut_match_check_6 is False:  #120 (line in Coconut source)
                    raise _coconut_FunctionMatchError('ScanM((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda b: (b, c), self.step(a))  #120 (line in Coconut source)

        return ScanM((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), self.begin)  #120 (line in Coconut source)


# Scanning:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin'))  #120 (line in Coconut source)

def scan(f: Scan[T.Any, T.Any], xs: T.Any) -> T.Any:  #126 (line in Coconut source)
    """
    scan :: Traversable t => Scan a b -> t a -> t b
    -- replaces each element with its result, from the left
    """  #130 (line in Coconut source)
    return mapAccumL(_step_of(f), f.begin, xs)[1]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #126 (line in Coconut source)


def scanr(f: Scan[T.Any, T.Any], xs: T.Any) -> T.Any:  #134 (line in Coconut source)
    """
    scanr :: Traversable t => Scan a b -> t a -> t b
    -- replaces each element with its result, from the right
    """  #138 (line in Coconut source)
    return mapAccumR(_step_of(f), f.begin, xs)[1]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #134 (line in Coconut source)


def _step_of(f: Scan[T.Any, T.Any]) -> _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #142 (line in Coconut source)
    return lambda x, a: runState(f.step(a), x)[::-1]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step_of)  #142 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def scanM(f: ScanM[T.Any, T.Any], xs: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    scanM :: (Traversable t, Monad m) => ScanM m a b -> t a -> m (t b)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, _coconut_partial(evalStateT, traverse(f.step, xs)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #146 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #153 (line in Coconut source)

def prescan(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Scan[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #153 (line in Coconut source)
    """
    prescan :: Fold a b -> Scan a b
    -- the fold's result before each element
    """  #157 (line in Coconut source)
    return Scan(lambda a: state(lambda x: (f.done(x), f.step(x, a))), f.begin)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #153 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #161 (line in Coconut source)

def postscan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> Scan[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #161 (line in Coconut source)
    """
    postscan :: Fold a b -> Scan a b
    -- the fold's result after each element
    """  #165 (line in Coconut source)
    return Scan(lambda a: state(lambda x: (lift((_coconut_comma_op), f.done, ident))(f.step(x, a))), f.begin)  #166 (line in Coconut source)


# Utilities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #161 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Scan[T.Any, T.Any]) -> T.Any:  #172 (line in Coconut source)
    """
    purely :: (forall x. (a -> State x b) -> x -> r) -> Scan a b -> r
    -- for functions that take the parts of a scan separately
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Scan[T.Any, T.Any]) -> T.Any:  #180 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> (x, b)) -> x -> r) -> Scan a b -> r
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(func)(_step_of(f), f.begin)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> T.Any:  #187 (line in Coconut source)
    """
    impurely :: (forall x. (a -> StateT x m b) -> m x -> r) -> ScanM m a b -> r
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> T.Any:  #194 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m (x, b)) -> m x -> r) -> ScanM m a b -> r
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(func)(lambda x, a: (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), runStateT(f.step(a), x)), f.begin)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #194 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #201 (line in Coconut source)

def generalize(f: Scan[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> ScanM[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #201 (line in Coconut source)
    """
    generalize :: Monad m => Scan a b -> ScanM m a b
    """  #204 (line in Coconut source)
    return ScanM(lambda a: StateT(_coconut_base_compose(_coconut_partial(runState, f.step(a)), (pure, 0, False))), pure(f.begin))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #201 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #208 (line in Coconut source)

def simplify(f: ScanM[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> Scan[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #208 (line in Coconut source)
    """
    simplify :: ScanM Identity a b -> Scan a b
    """  #211 (line in Coconut source)
    return Scan(lambda a: state(_coconut_base_compose(_coconut_partial(runStateT, f.step(a)), (_identity, 0, False))), _identity(f.begin))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #208 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> ScanM[T.Any, T.Any]:  #215 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> ScanM m a b -> ScanM n a b
    """  #218 (line in Coconut source)
    return ScanM(lambda a: StateT(_coconut_base_compose(_coconut_partial(runStateT, f.step(a)), (func, 0, False))), func(f.begin))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #215 (line in Coconut source)


def arrM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #222 (line in Coconut source)
    """
    arrM :: Monad m => (b -> m c) -> ScanM m b c
    """  #225 (line in Coconut source)
    return ScanM(lambda b: StateT(lambda x: (fmap)(lambda c: (c, x), func(b))), pure(()))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrM)  #222 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #229 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_6], f: Scan[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Scan[_coconut_typevar_A_6, _coconut_typevar_R_0]:  #229 (line in Coconut source)
    """
    premap :: (a -> b) -> Scan b r -> Scan a r
    """  #232 (line in Coconut source)
    return Scan(_coconut_base_compose(func, (f.step, 0, False)), f.begin)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #229 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> ScanM[T.Any, T.Any]:  #236 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> ScanM m b r -> ScanM m a r
    """  #239 (line in Coconut source)
    return ScanM(lambda a: StateT(lambda x: (bind)(func(a), (lambda b: runStateT(f.step(b), x)))), f.begin)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #236 (line in Coconut source)


__all__ = [  #243 (line in Coconut source)
    "Scan",  #244 (line in Coconut source)
    "ScanM",  #245 (line in Coconut source)
    "scan",  #246 (line in Coconut source)
    "scanM",  #247 (line in Coconut source)
    "scanr",  #248 (line in Coconut source)
    "prescan",  #249 (line in Coconut source)
    "postscan",  #250 (line in Coconut source)
    "purely",  #251 (line in Coconut source)
    "purely_",  #252 (line in Coconut source)
    "impurely",  #253 (line in Coconut source)
    "impurely_",  #254 (line in Coconut source)
    "generalize",  #255 (line in Coconut source)
    "simplify",  #256 (line in Coconut source)
    "hoists",  #257 (line in Coconut source)
    "arrM",  #258 (line in Coconut source)
    "premap",  #259 (line in Coconut source)
    "premapM"]  #260 (line in Coconut source)
