#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d83f76b

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Select.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Select: the selection monad transformer SelectT, for
search and games: an action picks its result knowing how good each choice
will turn out to be once the rest of the block has run.

    @do
    async def closest() -> Select[(int; int)]:
        x = await select(argmin$(?, range(10)))
        y = await select(argmin$(?, range(10)))
        return pure((x, y))
    runSelect(closest(), def ((x, y)) => abs(x * y - 42)) == (6, 7)

where argmin(score, xs) = min(xs, key=score). Each choice reruns the rest of
the block for every option that it scores, so this explores the whole tree.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)

from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import Pure  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_SelectT(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('run',)  #22 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_SelectT(_coconut.typing.NamedTuple("SelectT", [("run", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class SelectT(_coconut_data_fields_SelectT[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    newtype SelectT r m a = SelectT ((a -> m r) -> m a)
    -- SelectT(func) wraps a function that picks an a, given how to score
    --  one (both in the inner monad)
    """  #27 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('run',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __pure__(x: T.Any) -> SelectT[T.Any]:  #29 (line in Coconut source)
        return _coconut_tail_call_of(SelectT)(lambda _: pure(x))  #29 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> SelectT[_coconut_typevar_B_0]:  #31 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: SelectT(lambda _: pure(func(a))))  #31 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], SelectT[_coconut_typevar_B_1]]) -> SelectT[_coconut_typevar_B_1]:  #33 (line in Coconut source)
        _coconut_where_best_0 = lambda a, score: runSelectT(func(a), score)  #35 (line in Coconut source)

        return SelectT(lambda score: (bind)(self.run(lambda a: (bind)(_coconut_where_best_0(a, score), score)), (lambda a: _coconut_where_best_0(a, score))))  #34 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __fail__(msg: str) -> SelectT[T.Any]:  #38 (line in Coconut source)
        from prelude.base.classes import fail  #39 (line in Coconut source)
        return _coconut_tail_call_of(SelectT)(lambda _: fail(msg))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __empty__() -> SelectT[T.Any]:  #43 (line in Coconut source)
        from prelude.base.classes import empty  #44 (line in Coconut source)
        return _coconut_tail_call_of(SelectT)(lambda _: empty)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __alt__(self, other: SelectT[_coconut_typevar_B_2]) -> SelectT[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #47 (line in Coconut source)
        from prelude.base.classes import alt  #48 (line in Coconut source)
        return _coconut_tail_call_of(SelectT)(lambda score: alt(runSelectT(self, score), runSelectT(other, score)))  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def __lift__(m: T.Any) -> SelectT[T.Any]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(SelectT)(lambda _: m)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __liftIO__(io: T.Any) -> SelectT[T.Any]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(SelectT)(lambda _: liftIO(io))  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return "<SelectT>"  #57 (line in Coconut source)


#: Select r is SelectT r Identity

Select = SelectT  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def runSelectT(m: T.Any, score: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #64 (line in Coconut source)
    """
    runSelectT :: SelectT r m a -> (a -> m r) -> m a
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(((asTypeOf)(m, SelectT.__pure__(None))).run)(score)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSelectT)  #64 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def select(func: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]], _coconut_typevar_A_1]) -> SelectT[_coconut_typevar_A_1]:  #71 (line in Coconut source)
    """
    select :: ((a -> r) -> a) -> Select r a
    -- the scores that func sees are plain values, as are its results
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(SelectT)(lambda score: pure(func(lambda x: _unPure(score(x)))))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #71 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def runSelect(m: SelectT[_coconut_typevar_A_2], score: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> _coconut_typevar_A_2:  #79 (line in Coconut source)
    """
    runSelect :: Select r a -> (a -> r) -> a
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_unPure)(runSelectT(m, _coconut_base_compose(score, (pure, 0, False))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSelect)  #79 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    def _unPure(m: T.Any) -> T.Any:  #86 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_mark_as_match  #86 (line in Coconut source)
    def _unPure(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #86 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #86 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #86 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_sentinel  #88 (line in Coconut source)
                _coconut_match_temp_2 = False  # type: _coconut.bool  #88 (line in Coconut source)
                x = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_3 = Pure  #88 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _coconut_match_temp_3)):  #88 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_check_0 = False  #88 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                    if _coconut_match_temp_1:  #88 (line in Coconut source)
                        if TYPE_CHECKING:  #88 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_0  #88 (line in Coconut source)
                        else:  #88 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_tuple_getitem(_coconut_match_temp_0, _coconut_all_fields)  #88 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_4) >= 1:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #88 (line in Coconut source)
                            _coconut_match_temp_5 = (_coconut.len(_coconut_match_temp_4) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_4) <= _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {}) and _coconut_match_temp_4[i] == _coconut.getattr(_coconut_match_temp_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_0, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_0, "__match_args__") else _coconut.len(_coconut_match_temp_4) == 1  #88 (line in Coconut source)
                            if _coconut_match_temp_5:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                    if _coconut_match_check_0:  #88 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #88 (line in Coconut source)
                            x = _coconut_match_set_name_x  #88 (line in Coconut source)

                if not _coconut_match_check_0:  #88 (line in Coconut source)
                    if not _coconut_match_temp_1:  #88 (line in Coconut source)
                        if TYPE_CHECKING:  #88 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_0, Pure)  #88 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_self_match(Pure, _coconut_match_temp_0)  #88 (line in Coconut source)
                        else:  #88 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_self_match(Pure, _coconut_match_temp_0)  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                    if _coconut_match_check_0:  #88 (line in Coconut source)
                        _coconut_match_check_0 = False  #88 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                            if _coconut_match_temp_2:  #88 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_0  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                            if _coconut_match_check_0:  #88 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #88 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #88 (line in Coconut source)

                        if not _coconut_match_check_0:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                            if not _coconut_match_temp_2:  #88 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #88 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_6) is not _coconut.tuple:  #88 (line in Coconut source)
                                    raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #88 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_6) < 1:  #88 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_6),))  #88 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_0, _coconut_match_temp_6[0], _coconut_sentinel)  #88 (line in Coconut source)
                                if _coconut_match_temp_7 is not _coconut_sentinel:  #88 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_7  #88 (line in Coconut source)
                                    _coconut_match_check_0 = True  #88 (line in Coconut source)
                            if _coconut_match_check_0:  #88 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #88 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #88 (line in Coconut source)





            if _coconut_match_check_0:  #88 (line in Coconut source)

                    return x  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                m = _coconut_sentinel  #89 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #89 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_8  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #89 (line in Coconut source)
                    m = _coconut_match_set_name_m  #89 (line in Coconut source)

            if _coconut_match_check_0:  #89 (line in Coconut source)

                    raise TypeError("Select: expected no effects (use SelectT), but got {_coconut_format_0!r}".format(_coconut_format_0=(m)))  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unPure:', _coconut_match_args)  #86 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def mapSelectT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> SelectT[T.Any]:  #93 (line in Coconut source)
    """
    mapSelectT :: (m a -> m a) -> SelectT r m a -> SelectT r m a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(SelectT)(lambda score: func(runSelectT(m, score)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSelectT)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def selectToContT(m: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    selectToContT :: Monad m => SelectT r m a -> ContT r m a
    """  #103 (line in Coconut source)
    from prelude.Control.Monad.Trans.Cont import ContT  #104 (line in Coconut source)
    return _coconut_tail_call_of(ContT)(lambda k: (bind)(runSelectT(m, k), k))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectToContT)  #100 (line in Coconut source)


__all__ = ["SelectT", "Select", "runSelectT", "select", "runSelect", "mapSelectT", "selectToContT"]  #108 (line in Coconut source)
