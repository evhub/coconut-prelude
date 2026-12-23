#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10245920

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
    def _coconut_case_def_exhaustiveness_check_0_0(fx: (_coconut.typing.Tuple[T.Any, T.Any]), ay: (_coconut.typing.Tuple[T.Any, T.Any])) -> None:  #24 (line in Coconut source)
        if _coconut.isinstance(fx, _coconut.tuple) and _coconut.len(fx) == 2:  #24 (line in Coconut source)
            if _coconut.isinstance(ay, _coconut.tuple) and _coconut.len(ay) == 2:  #24 (line in Coconut source)
                pass  #24 (line in Coconut source)
            else:  #24 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(ay, ay if not _coconut.isinstance(ay, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)
        else:  #24 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(fx, fx if not _coconut.isinstance(fx, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #24 (line in Coconut source)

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

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> Scan[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #36 (line in Coconut source)
        return Scan(_coconut_base_compose(self.step, (_coconut_partial(fmap, func), 0, False)), self.begin)  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: T.Any) -> Scan[T.Any, T.Any]:  #39 (line in Coconut source)
        return Scan(lambda _: State.__pure__(x), ())  #39 (line in Coconut source)


    def __ap__(self, other: Scan[_coconut_typevar_A_0, T.Any]) -> Scan[_coconut_typevar_A_0, T.Any]:  #41 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #42 (line in Coconut source)
            else:  #41 (line in Coconut source)
                try: a = _coconut_lambda_locals_0['a'] if 'a' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #41 (line in Coconut source)
                except _coconut.NameError: pass  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_combined(runState(self.step(a), x), runState(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #42 (line in Coconut source)
            else:  #41 (line in Coconut source)
                @_coconut_tco  #41 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #41 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
                    _coconut_match_check_1 = False  #41 (line in Coconut source)
                    if TYPE_CHECKING:  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #41 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #41 (line in Coconut source)
                        x = _coconut_sentinel  #41 (line in Coconut source)
                        y = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #41 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #41 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_2[1]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_1 = True  #41 (line in Coconut source)
                    if _coconut_match_check_1:  #41 (line in Coconut source)
                        x = _coconut_match_set_name_x  #41 (line in Coconut source)
                        y = _coconut_match_set_name_y  #41 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #41 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'a => state(def ((x, y)) => _combined(runState(self.step(a), x), runState(other.step(a), y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #41 (line in Coconut source)
                        raise _coconut_FunctionMatchError('a => state(def ((x, y)) => _combined(runState(self.step(a), x), runState(other.step(a), y))),', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)
                    return _coconut_tail_call_of(_combined)(runState(self.step(a), x), runState(other.step(a), y))  #42 (line in Coconut source)

            return _coconut_lambda_0  #41 (line in Coconut source)
        return Scan(  #41 (line in Coconut source)
            lambda a: state(((lambda _coconut_lambda_arg_0: ([(_combined(runState(self.step(a), x), runState(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))),  #42 (line in Coconut source)
            (self.begin, other.begin))  #43 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __mappend__(self, other: Scan[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> Scan[_coconut_typevar_A_0, _coconut_typevar_B_0]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __mempty__() -> Scan[T.Any, T.Any]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Scan.__pure__)(mempty)  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Scan[T.Any, T.Any]:  #51 (line in Coconut source)
        return _coconut_tail_call_of(premap)(f, fmap(g, self))  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Scan[T.Any, T.Any]:  #54 (line in Coconut source)
        return Scan(_coconut_base_compose(func, (State.__pure__, 0, False)), ())  #54 (line in Coconut source)


    def __andThen__(self, other: Scan[_coconut_typevar_B_0, T.Any]) -> Scan[_coconut_typevar_A_0, T.Any]:  #56 (line in Coconut source)
        def step(a: _coconut_typevar_A_0, xy: (_coconut.typing.Tuple[T.Any, T.Any])) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #57 (line in Coconut source)
            x, y = xy  #58 (line in Coconut source)
            b, new_x = runState(self.step(a), x)  #59 (line in Coconut source)
            c, new_y = runState(other.step(b), y)  #60 (line in Coconut source)
            return (c, (new_x, new_y))  #61 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut_typevar_A_0": lambda: _coconut_typevar_A_0, "_coconut": lambda: _coconut, "T": lambda: T})  #57 (line in Coconut source)


        return Scan(lambda a: state(_coconut_partial(step, a)), (self.begin, other.begin))  #63 (line in Coconut source)


    def __first__(self) -> Scan[(_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_0, T.Any])]:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #66 (line in Coconut source)
        else:  #66 (line in Coconut source)
            @_coconut_tco  #66 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #66 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
                _coconut_match_check_2 = False  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #66 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #66 (line in Coconut source)
                    a = _coconut_sentinel  #66 (line in Coconut source)
                    c = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #66 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #66 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #66 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[0]  #66 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_3[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_2 = True  #66 (line in Coconut source)
                if _coconut_match_check_2:  #66 (line in Coconut source)
                    a = _coconut_match_set_name_a  #66 (line in Coconut source)
                    c = _coconut_match_set_name_c  #66 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #66 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Scan((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)
                if _coconut_match_check_2 is False:  #66 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Scan((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda b: (b, c), self.step(a))  #66 (line in Coconut source)

        return Scan((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), self.begin)  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin'))  #66 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_ScanM(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #69 (line in Coconut source)
        __match_args__ = ('step', 'begin')  #69 (line in Coconut source)
        def __new__(cls, step: '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]', begin: 'T.Any'):  #69 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def step(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def begin(self) -> 'T.Any':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_ScanM(_coconut.typing.NamedTuple("ScanM", [("step", '_coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]'), ("begin", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class ScanM(_coconut_data_fields_ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1], LiftedNum, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1]):  #69 (line in Coconut source)
    """
    data ScanM m a b = forall x. ScanM (a -> StateT x m b) (m x)
    """  #72 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('step', 'begin')  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        step: _coconut.typing.Callable[[_coconut_typevar_A_1], StateT[T.Any, T.Any, _coconut_typevar_B_1]]  #69 (line in Coconut source)
        begin: T.Any  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, begin,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_1]) -> ScanM[_coconut_typevar_A_1, _coconut_typevar_C_1]:  #74 (line in Coconut source)
        return ScanM(_coconut_base_compose(self.step, (_coconut_partial(fmap, func), 0, False)), self.begin)  #74 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __pure__(x: T.Any) -> ScanM[T.Any, T.Any]:  #77 (line in Coconut source)
        return ScanM(lambda _: StateT.__pure__(x), pure(()))  #77 (line in Coconut source)


    def __ap__(self, other: ScanM[_coconut_typevar_A_1, T.Any]) -> ScanM[_coconut_typevar_A_1, T.Any]:  #79 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                a = _coconut.typing.cast(_coconut.typing.Any, None)  #80 (line in Coconut source)
            else:  #79 (line in Coconut source)
                try: a = _coconut_lambda_locals_1['a'] if 'a' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #79 (line in Coconut source)
                except _coconut.NameError: pass  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #80 (line in Coconut source)
            else:  #79 (line in Coconut source)
                @_coconut_tco  #79 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #79 (line in Coconut source)
                def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
                    _coconut_match_check_3 = False  #79 (line in Coconut source)
                    if TYPE_CHECKING:  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #79 (line in Coconut source)
                        x = _coconut_sentinel  #79 (line in Coconut source)
                        y = _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #79 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #79 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #79 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_4[1]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_3 = True  #79 (line in Coconut source)
                    if _coconut_match_check_3:  #79 (line in Coconut source)
                        x = _coconut_match_set_name_x  #79 (line in Coconut source)
                        y = _coconut_match_set_name_y  #79 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #79 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'a => StateT(def ((x, y)) => liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
                    if _coconut_match_check_3 is False:  #79 (line in Coconut source)
                        raise _coconut_FunctionMatchError('a => StateT(def ((x, y)) => liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))),', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)
                    return _coconut_tail_call_of(liftA2)(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))  #80 (line in Coconut source)

            return _coconut_lambda_2  #79 (line in Coconut source)
        return ScanM(  #79 (line in Coconut source)
            lambda a: StateT(((lambda _coconut_lambda_arg_0: ([(liftA2(_combined, runStateT(self.step(a), x), runStateT(other.step(a), y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: a, ))))),  #80 (line in Coconut source)
            liftA2((_coconut_comma_op), self.begin, other.begin))  #81 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mappend__(self, other: ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> ScanM[_coconut_typevar_A_1, _coconut_typevar_B_1]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #84 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def __mempty__() -> ScanM[T.Any, T.Any]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(ScanM.__pure__)(mempty)  #87 (line in Coconut source)


    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #89 (line in Coconut source)
        return ScanM(_coconut_base_compose(f, (self.step, 0, False), (_coconut_partial(fmap, g), 0, False)), self.begin)  #90 (line in Coconut source)


    @staticmethod  #92 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #93 (line in Coconut source)
        return ScanM(_coconut_base_compose(func, (StateT.__pure__, 0, False)), pure(()))  #93 (line in Coconut source)


    def __andThen__(self, other: ScanM[_coconut_typevar_B_1, T.Any]) -> ScanM[_coconut_typevar_A_1, T.Any]:  #95 (line in Coconut source)
        @_coconut_tco  #96 (line in Coconut source)
        def step(a: _coconut_typevar_A_1, xy: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #96 (line in Coconut source)
            @_coconut_tco  #97 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
            def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
                _coconut_match_check_4 = False  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                    b = _coconut_sentinel  #97 (line in Coconut source)
                    x = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #97 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_4 = True  #97 (line in Coconut source)
                if _coconut_match_check_4:  #97 (line in Coconut source)
                    b = _coconut_match_set_name_b  #97 (line in Coconut source)
                    x = _coconut_match_set_name_x  #97 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #97 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runStateT(self.step(a), xy[0]) `bind` (def ((b, x)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
                if _coconut_match_check_4 is False:  #97 (line in Coconut source)
                    raise _coconut_FunctionMatchError('runStateT(self.step(a), xy[0]) `bind` (def ((b, x)) => (', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((c, (x, y))) for [c, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #98 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #97 (line in Coconut source)
                    def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
                        _coconut_match_check_5 = False  #97 (line in Coconut source)
                        if TYPE_CHECKING:  #97 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_sentinel  #97 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #97 (line in Coconut source)
                            c = _coconut_sentinel  #97 (line in Coconut source)
                            y = _coconut_sentinel  #97 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)
                        if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
                            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_args[0]  #97 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #97 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_6[0]  #97 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_6[1]  #97 (line in Coconut source)
                                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                    _coconut_match_check_5 = True  #97 (line in Coconut source)
                        if _coconut_match_check_5:  #97 (line in Coconut source)
                            c = _coconut_match_set_name_c  #97 (line in Coconut source)
                            y = _coconut_match_set_name_y  #97 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #97 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runStateT(other.step(b), xy[1]) |> fmap$(def ((c, y)) => (c, (x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
                        if _coconut_match_check_5 is False:  #97 (line in Coconut source)
                            raise _coconut_FunctionMatchError('runStateT(other.step(b), xy[1]) |> fmap$(def ((c, y)) => (c, (x, y)))', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)
                        return (c, (x, y))  #98 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((c, (x, y))) for [c, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4), runStateT(other.step(b), xy[1]))  #98 (line in Coconut source)

            return _coconut_tail_call_of((bind))(runStateT(self.step(a), xy[0]), (_coconut_lambda_3))  #97 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "_coconut": lambda: _coconut, "T": lambda: T})  #96 (line in Coconut source)


        return ScanM(lambda a: StateT(_coconut_partial(step, a)), liftA2((_coconut_comma_op), self.begin, other.begin))  #101 (line in Coconut source)


    def __first__(self) -> ScanM[(_coconut.typing.Tuple[_coconut_typevar_A_1, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #103 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #104 (line in Coconut source)
        else:  #104 (line in Coconut source)
            @_coconut_tco  #104 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #104 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
                _coconut_match_check_6 = False  #104 (line in Coconut source)
                if TYPE_CHECKING:  #104 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #104 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #104 (line in Coconut source)
                    a = _coconut_sentinel  #104 (line in Coconut source)
                    c = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #104 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #104 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #104 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_7[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_6 = True  #104 (line in Coconut source)
                if _coconut_match_check_6:  #104 (line in Coconut source)
                    a = _coconut_match_set_name_a  #104 (line in Coconut source)
                    c = _coconut_match_set_name_c  #104 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #104 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'ScanM((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
                if _coconut_match_check_6 is False:  #104 (line in Coconut source)
                    raise _coconut_FunctionMatchError('ScanM((def ((a, c)) => self.step(a) |> fmap$(b => (b, c))), self.begin)', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(lambda b: (b, c), self.step(a))  #104 (line in Coconut source)

        return ScanM((((lambda _coconut_lambda_arg_0: ([((fmap)(lambda b: (b, c), self.step(a))) for [a, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), self.begin)  #104 (line in Coconut source)


# Scanning:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'begin'))  #104 (line in Coconut source)

def scan(f: Scan[T.Any, T.Any], xs: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    scan :: Traversable t => Scan a b -> t a -> t b
    -- replaces each element with its result, from the left
    """  #114 (line in Coconut source)
    return mapAccumL(_step_of(f), f.begin, xs)[1]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #110 (line in Coconut source)


def scanr(f: Scan[T.Any, T.Any], xs: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    scanr :: Traversable t => Scan a b -> t a -> t b
    -- replaces each element with its result, from the right
    """  #122 (line in Coconut source)
    return mapAccumR(_step_of(f), f.begin, xs)[1]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #118 (line in Coconut source)


def _step_of(f: Scan[T.Any, T.Any]) -> _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]:  #126 (line in Coconut source)
    return lambda x, a: runState(f.step(a), x)[::-1]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step_of)  #126 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def scanM(f: ScanM[T.Any, T.Any], xs: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    scanM :: (Traversable t, Monad m) => ScanM m a b -> t a -> m (t b)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((bind))(f.begin, _coconut_partial(evalStateT, traverse(f.step, xs)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #130 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #137 (line in Coconut source)

def prescan(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Scan[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #137 (line in Coconut source)
    """
    prescan :: Fold a b -> Scan a b
    -- the fold's result before each element
    """  #141 (line in Coconut source)
    return Scan(lambda a: state(lambda x: (f.done(x), f.step(x, a))), f.begin)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescan)  #137 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #145 (line in Coconut source)

def postscan(f: Fold[_coconut_typevar_A_3, _coconut_typevar_B_3]) -> Scan[_coconut_typevar_A_3, _coconut_typevar_B_3]:  #145 (line in Coconut source)
    """
    postscan :: Fold a b -> Scan a b
    -- the fold's result after each element
    """  #149 (line in Coconut source)
    return Scan(lambda a: state(lambda x: (lift((_coconut_comma_op), f.done, ident))(f.step(x, a))), f.begin)  #150 (line in Coconut source)


# Utilities:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscan)  #145 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def purely(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Scan[T.Any, T.Any]) -> T.Any:  #156 (line in Coconut source)
    """
    purely :: (forall x. (a -> State x b) -> x -> r) -> Scan a b -> r
    -- for functions that take the parts of a scan separately
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def purely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: Scan[T.Any, T.Any]) -> T.Any:  #164 (line in Coconut source)
    """
    purely_ :: (forall x. (x -> a -> (x, b)) -> x -> r) -> Scan a b -> r
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(func)(_step_of(f), f.begin)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(purely_)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def impurely(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> T.Any:  #171 (line in Coconut source)
    """
    impurely :: (forall x. (a -> StateT x m b) -> m x -> r) -> ScanM m a b -> r
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(func)(f.step, f.begin)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def impurely_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> T.Any:  #178 (line in Coconut source)
    """
    impurely_ :: Monad m => (forall x. (x -> a -> m (x, b)) -> m x -> r) -> ScanM m a b -> r
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(func)(lambda x, a: (fmap)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), runStateT(f.step(a), x)), f.begin)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impurely_)  #178 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #185 (line in Coconut source)

def generalize(f: Scan[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> ScanM[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #185 (line in Coconut source)
    """
    generalize :: Monad m => Scan a b -> ScanM m a b
    """  #188 (line in Coconut source)
    return ScanM(lambda a: StateT(_coconut_base_compose(_coconut_partial(runState, f.step(a)), (pure, 0, False))), pure(f.begin))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generalize)  #185 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #192 (line in Coconut source)

def simplify(f: ScanM[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> Scan[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #192 (line in Coconut source)
    """
    simplify :: ScanM Identity a b -> Scan a b
    """  #195 (line in Coconut source)
    return Scan(lambda a: state(_coconut_base_compose(_coconut_partial(runStateT, f.step(a)), (_identity, 0, False))), _identity(f.begin))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplify)  #192 (line in Coconut source)


def hoists(func: _coconut.typing.Callable[[T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> ScanM[T.Any, T.Any]:  #199 (line in Coconut source)
    """
    hoists :: (forall x. m x -> n x) -> ScanM m a b -> ScanM n a b
    """  #202 (line in Coconut source)
    return ScanM(lambda a: StateT(_coconut_base_compose(_coconut_partial(runStateT, f.step(a)), (func, 0, False))), func(f.begin))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoists)  #199 (line in Coconut source)


def arrM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ScanM[T.Any, T.Any]:  #206 (line in Coconut source)
    """
    arrM :: Monad m => (b -> m c) -> ScanM m b c
    """  #209 (line in Coconut source)
    return ScanM(lambda b: StateT(lambda x: (fmap)(lambda c: (c, x), func(b))), pure(()))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrM)  #206 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #213 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #213 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #213 (line in Coconut source)

def premap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_6], f: Scan[_coconut_typevar_B_6, _coconut_typevar_R_0]) -> Scan[_coconut_typevar_A_6, _coconut_typevar_R_0]:  #213 (line in Coconut source)
    """
    premap :: (a -> b) -> Scan b r -> Scan a r
    """  #216 (line in Coconut source)
    return Scan(_coconut_base_compose(func, (f.step, 0, False)), f.begin)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premap)  #213 (line in Coconut source)


def premapM(func: _coconut.typing.Callable[[T.Any], T.Any], f: ScanM[T.Any, T.Any]) -> ScanM[T.Any, T.Any]:  #220 (line in Coconut source)
    """
    premapM :: Monad m => (a -> m b) -> ScanM m b r -> ScanM m a r
    """  #223 (line in Coconut source)
    return ScanM(lambda a: StateT(lambda x: (bind)(func(a), (lambda b: runStateT(f.step(b), x)))), f.begin)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(premapM)  #220 (line in Coconut source)


__all__ = [  #227 (line in Coconut source)
    "Scan",  #228 (line in Coconut source)
    "ScanM",  #229 (line in Coconut source)
    "scan",  #230 (line in Coconut source)
    "scanM",  #231 (line in Coconut source)
    "scanr",  #232 (line in Coconut source)
    "prescan",  #233 (line in Coconut source)
    "postscan",  #234 (line in Coconut source)
    "purely",  #235 (line in Coconut source)
    "purely_",  #236 (line in Coconut source)
    "impurely",  #237 (line in Coconut source)
    "impurely_",  #238 (line in Coconut source)
    "generalize",  #239 (line in Coconut source)
    "simplify",  #240 (line in Coconut source)
    "hoists",  #241 (line in Coconut source)
    "arrM",  #242 (line in Coconut source)
    "premap",  #243 (line in Coconut source)
    "premapM"]  #244 (line in Coconut source)
