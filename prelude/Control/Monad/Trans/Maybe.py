#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0c2bf98

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Maybe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Maybe: the MaybeT monad transformer, which adds
failure (Nothing) to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)


class MaybeT(_coconut.collections.namedtuple("MaybeT", ('action',))):  #13 (line in Coconut source)
    """
    newtype MaybeT m a = MaybeT {runMaybeT :: m (Maybe a)}
    -- MaybeT(m) wraps an inner monadic Maybe; binds are run by a loop, so
    --  long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself
    """  #19 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('action',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #13 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> MaybeT:  #21 (line in Coconut source)
        return _coconut_tail_call(MaybeT, pure(Just(x)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> MaybeT:  #23 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda a: MaybeT(pure(Just(func(a)))))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __bind__(self, func: T.Any) -> MaybeT:  #25 (line in Coconut source)
        return _coconut_tail_call(MaybeT, Bind(self, func))  #25 (line in Coconut source)


    @staticmethod  #27 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def __fail__(msg: str) -> MaybeT:  #28 (line in Coconut source)
        return _coconut_tail_call(MaybeT, pure(nothing))  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def __empty__() -> MaybeT:  #31 (line in Coconut source)
        return _coconut_tail_call(MaybeT, pure(nothing))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __alt__(self, other: MaybeT) -> MaybeT:  #33 (line in Coconut source)
        return _coconut_tail_call(MaybeT, (bind)(runMaybeT(self), (lambda ma: pure(ma) if (isinstance)(ma, Just) else runMaybeT(other))))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __lift__(m: T.Any) -> MaybeT:  #37 (line in Coconut source)
        return _coconut_tail_call(MaybeT, fmap(Just, m))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __liftIO__(io: T.Any) -> MaybeT:  #40 (line in Coconut source)
        return _coconut_tail_call(MaybeT.__lift__, liftIO(io))  #40 (line in Coconut source)


    def __repr__(self) -> str:  #42 (line in Coconut source)
        return "<MaybeT>"  #42 (line in Coconut source)



_nullMaybeT: MaybeT = MaybeT(pure(nothing))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def asMaybeT(m: T.Any) -> MaybeT:  #48 (line in Coconut source)
    """
    asMaybeT :: MaybeT m a -> MaybeT m a
    -- resolves placeholders like pure(x) and lift(m) to MaybeT
    """  #52 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullMaybeT)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asMaybeT)  #55 (line in Coconut source)

def _continue(ma: Maybe[T.Any], next_cont: T.Any, rest: T.Tuple[T.Any, ...]) -> T.Any:  #56 (line in Coconut source)
    return _run(asMaybeT(next_cont(ma.x)), rest) if (isinstance)(ma, Just) else pure(nothing)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #59 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def _run(m: MaybeT, conts: T.Tuple[T.Any, ...]) -> T.Any:  #60 (line in Coconut source)
    _coconut_match_to_0 = m.action  #61 (line in Coconut source)
    _coconut_match_check_0 = False  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        inner = _coconut_sentinel  #61 (line in Coconut source)
        cont = _coconut_sentinel  #61 (line in Coconut source)
    _coconut_match_temp_1 = Bind  #61 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #61 (line in Coconut source)
    _coconut_match_check_0 = True  #61 (line in Coconut source)
    if _coconut_match_check_0:  #61 (line in Coconut source)
        _coconut_match_check_0 = False  #61 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #61 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #61 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Bind)) and (_coconut.len(_coconut_match_to_0) >= 2):  #61 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_to_0[0]  #61 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_to_0[1]  #61 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 2  #61 (line in Coconut source)
                if _coconut_match_temp_2:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #61 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #61 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #61 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Bind)):  #61 (line in Coconut source)
                _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_check_0 = False  #61 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #61 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #61 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)

                if not _coconut_match_check_0:  #61 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #61 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #61 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #61 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #61 (line in Coconut source)
                            raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #61 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 2:  #61 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #61 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #61 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[1], _coconut_sentinel)  #61 (line in Coconut source)
                        if (_coconut_match_temp_4 is not _coconut_sentinel) and (_coconut_match_temp_5 is not _coconut_sentinel):  #61 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_4  #61 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_5  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    if _coconut_match_check_0:  #61 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #61 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #61 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #61 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #61 (line in Coconut source)




    if _coconut_match_check_0:  #61 (line in Coconut source)
        return _coconut_tail_call(_run, asMaybeT(inner), (cont, conts))  #62 (line in Coconut source)
    result = m.action  #63 (line in Coconut source)
    if not conts:  #64 (line in Coconut source)
        return result  #65 (line in Coconut source)
    next_cont, rest = conts  #66 (line in Coconut source)
    _coconut_match_to_1 = result  #67 (line in Coconut source)
    _coconut_match_check_1 = False  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        a = _coconut_sentinel  #67 (line in Coconut source)
    _coconut_match_temp_7 = Pure  #67 (line in Coconut source)
    _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_7, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_7)  #67 (line in Coconut source)
    _coconut_match_check_1 = True  #67 (line in Coconut source)
    if _coconut_match_check_1:  #67 (line in Coconut source)
        _coconut_match_check_1 = False  #67 (line in Coconut source)
        if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
            if (_coconut_match_temp_6) and (_coconut.isinstance(_coconut_match_to_1, Pure)) and (_coconut.len(_coconut_match_to_1) >= 1):  #67 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_to_1  #67 (line in Coconut source)
                _coconut_match_temp_10 = Just  #67 (line in Coconut source)
                _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_10, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_10)  #67 (line in Coconut source)
                _coconut_match_temp_14 = _coconut.len(_coconut_match_temp_8) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {}) and _coconut_match_temp_8[i] == _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_8, "__match_args__") else _coconut.len(_coconut_match_temp_8) == 1  #67 (line in Coconut source)
                if _coconut_match_temp_14:  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                _coconut_match_check_1 = False  #67 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                    if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_match_temp_8[0], Just)) and (_coconut.len(_coconut_match_temp_8[0]) >= 1):  #67 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[0][0]  #67 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut.len(_coconut_match_temp_8[0]) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_8[0], "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8[0], "_coconut_data_defaults", {}) and _coconut_match_temp_8[0][i] == _coconut.getattr(_coconut_match_temp_8[0], "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_8[0], "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_8[0], "__match_args__") else _coconut.len(_coconut_match_temp_8[0]) == 1  #67 (line in Coconut source)
                        if _coconut_match_temp_11:  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
                    if _coconut_match_check_1:  #67 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                            a = _coconut_match_set_name_a  #67 (line in Coconut source)

                if not _coconut_match_check_1:  #67 (line in Coconut source)
                    if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_match_temp_8[0], Just)):  #67 (line in Coconut source)
                        _coconut_match_check_1 = True  #67 (line in Coconut source)
                    if _coconut_match_check_1:  #67 (line in Coconut source)
                        _coconut_match_check_1 = False  #67 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_8[0]) in _coconut_self_match_types:  #67 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_8[0]  #67 (line in Coconut source)
                                _coconut_match_check_1 = True  #67 (line in Coconut source)
                            if _coconut_match_check_1:  #67 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #67 (line in Coconut source)

                        if not _coconut_match_check_1:  #67 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                            if not _coconut_type(_coconut_match_temp_8[0]) in _coconut_self_match_types:  #67 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #67 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #67 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #67 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_12) < 1:  #67 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #67 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(_coconut_match_temp_8[0], _coconut_match_temp_12[0], _coconut_sentinel)  #67 (line in Coconut source)
                                if _coconut_match_temp_13 is not _coconut_sentinel:  #67 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_13  #67 (line in Coconut source)
                                    _coconut_match_check_1 = True  #67 (line in Coconut source)
                            if _coconut_match_check_1:  #67 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #67 (line in Coconut source)





        if not _coconut_match_check_1:  #67 (line in Coconut source)
            if (not _coconut_match_temp_6) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #67 (line in Coconut source)
                _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                _coconut_match_check_1 = False  #67 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #67 (line in Coconut source)
                        _coconut_match_temp_16 = Just  #67 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #67 (line in Coconut source)
                        _coconut_match_check_1 = True  #67 (line in Coconut source)
                    if _coconut_match_check_1:  #67 (line in Coconut source)
                        _coconut_match_check_1 = False  #67 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                            if (_coconut_match_temp_15) and (_coconut.isinstance(_coconut_match_to_1, Just)) and (_coconut.len(_coconut_match_to_1) >= 1):  #67 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_to_1[0]  #67 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut.len(_coconut_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_to_1[i] == _coconut.getattr(_coconut_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_1, "__match_args__") else _coconut.len(_coconut_match_to_1) == 1  #67 (line in Coconut source)
                                if _coconut_match_temp_17:  #67 (line in Coconut source)
                                    _coconut_match_check_1 = True  #67 (line in Coconut source)
                            if _coconut_match_check_1:  #67 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #67 (line in Coconut source)

                        if not _coconut_match_check_1:  #67 (line in Coconut source)
                            if (not _coconut_match_temp_15) and (_coconut.isinstance(_coconut_match_to_1, Just)):  #67 (line in Coconut source)
                                _coconut_match_check_1 = True  #67 (line in Coconut source)
                            if _coconut_match_check_1:  #67 (line in Coconut source)
                                _coconut_match_check_1 = False  #67 (line in Coconut source)
                                if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                                    if _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #67 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_to_1  #67 (line in Coconut source)
                                        _coconut_match_check_1 = True  #67 (line in Coconut source)
                                    if _coconut_match_check_1:  #67 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #67 (line in Coconut source)

                                if not _coconut_match_check_1:  #67 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #67 (line in Coconut source)
                                        _coconut_match_temp_18 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #67 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_18, _coconut.tuple):  #67 (line in Coconut source)
                                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #67 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_18) < 1:  #67 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_18),))  #67 (line in Coconut source)
                                        _coconut_match_temp_19 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_18[0], _coconut_sentinel)  #67 (line in Coconut source)
                                        if _coconut_match_temp_19 is not _coconut_sentinel:  #67 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_19  #67 (line in Coconut source)
                                            _coconut_match_check_1 = True  #67 (line in Coconut source)
                                    if _coconut_match_check_1:  #67 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #67 (line in Coconut source)





                if not _coconut_match_check_1:  #67 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #67 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #67 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple):  #67 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #67 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_20) < 1:  #67 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #67 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_20[0], _coconut_sentinel)  #67 (line in Coconut source)
                        if _coconut_match_temp_21 is not _coconut_sentinel:  #67 (line in Coconut source)
                            _coconut_match_temp_23 = Just  #67 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.getattr(_coconut_match_temp_23, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_23)  #67 (line in Coconut source)
                            _coconut_match_check_1 = True  #67 (line in Coconut source)
                    if _coconut_match_check_1:  #67 (line in Coconut source)
                        _coconut_match_check_1 = False  #67 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                            if (_coconut_match_temp_22) and (_coconut.isinstance(_coconut_match_temp_21, Just)) and (_coconut.len(_coconut_match_temp_21) >= 1):  #67 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_21[0]  #67 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut.len(_coconut_match_temp_21) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_21, "_coconut_data_defaults", {}) and _coconut_match_temp_21[i] == _coconut.getattr(_coconut_match_temp_21, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_21, "__match_args__") else _coconut.len(_coconut_match_temp_21) == 1  #67 (line in Coconut source)
                                if _coconut_match_temp_24:  #67 (line in Coconut source)
                                    _coconut_match_check_1 = True  #67 (line in Coconut source)
                            if _coconut_match_check_1:  #67 (line in Coconut source)
                                if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                    a = _coconut_match_set_name_a  #67 (line in Coconut source)

                        if not _coconut_match_check_1:  #67 (line in Coconut source)
                            if (not _coconut_match_temp_22) and (_coconut.isinstance(_coconut_match_temp_21, Just)):  #67 (line in Coconut source)
                                _coconut_match_check_1 = True  #67 (line in Coconut source)
                            if _coconut_match_check_1:  #67 (line in Coconut source)
                                _coconut_match_check_1 = False  #67 (line in Coconut source)
                                if not _coconut_match_check_1 and not TYPE_CHECKING:  #67 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_21) in _coconut_self_match_types:  #67 (line in Coconut source)
                                        _coconut_match_set_name_a = _coconut_match_temp_21  #67 (line in Coconut source)
                                        _coconut_match_check_1 = True  #67 (line in Coconut source)
                                    if _coconut_match_check_1:  #67 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #67 (line in Coconut source)

                                if not _coconut_match_check_1:  #67 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_sentinel  #67 (line in Coconut source)
                                    if not _coconut_type(_coconut_match_temp_21) in _coconut_self_match_types:  #67 (line in Coconut source)
                                        _coconut_match_temp_25 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #67 (line in Coconut source)
                                        if not _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple):  #67 (line in Coconut source)
                                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #67 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_25) < 1:  #67 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_25),))  #67 (line in Coconut source)
                                        _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_21, _coconut_match_temp_25[0], _coconut_sentinel)  #67 (line in Coconut source)
                                        if _coconut_match_temp_26 is not _coconut_sentinel:  #67 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_26  #67 (line in Coconut source)
                                            _coconut_match_check_1 = True  #67 (line in Coconut source)
                                    if _coconut_match_check_1:  #67 (line in Coconut source)
                                        if _coconut_match_set_name_a is not _coconut_sentinel:  #67 (line in Coconut source)
                                            a = _coconut_match_set_name_a  #67 (line in Coconut source)








    if _coconut_match_check_1:  #67 (line in Coconut source)
        return _coconut_tail_call(_run, asMaybeT(next_cont(a)), rest)  #68 (line in Coconut source)
    return _coconut_tail_call((bind), result, (lambda ma: _continue(ma, next_cont, rest)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #71 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def runMaybeT(m: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    runMaybeT :: MaybeT m a -> m (Maybe a)
    """  #75 (line in Coconut source)
    return _coconut_tail_call(_run, asMaybeT(m), ())  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeT)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def hoistMaybe(m: Maybe[T.Any]) -> MaybeT:  #79 (line in Coconut source)
    """
    hoistMaybe :: Applicative m => Maybe b -> MaybeT m b
    """  #82 (line in Coconut source)
    return _coconut_tail_call(MaybeT, pure(m))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistMaybe)  #85 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def mapMaybeT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> MaybeT:  #86 (line in Coconut source)
    """
    mapMaybeT :: (m (Maybe a) -> n (Maybe b)) -> MaybeT m a -> MaybeT n b
    """  #89 (line in Coconut source)
    return _coconut_tail_call(MaybeT, func(runMaybeT(m)))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeT)  #92 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def maybeToExceptT(err: T.Any, m: T.Any) -> T.Any:  #93 (line in Coconut source)
    """
    maybeToExceptT :: Functor m => e -> MaybeT m a -> ExceptT e m a
    """  #96 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import ExceptT  #97 (line in Coconut source)
    return _coconut_tail_call(ExceptT, fmap(lambda ma: Right(ma.x) if (isinstance)(ma, Just) else Left(err), runMaybeT(m)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToExceptT)  #100 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def exceptToMaybeT(m: T.Any) -> MaybeT:  #101 (line in Coconut source)
    """
    exceptToMaybeT :: Functor m => ExceptT e m a -> MaybeT m a
    """  #104 (line in Coconut source)
    from prelude.Control.Monad.Trans.Except import runExceptT  #105 (line in Coconut source)
    return _coconut_tail_call(MaybeT, fmap(lambda ea: Just(ea.x) if (isinstance)(ea, Right) else nothing, runExceptT(m)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptToMaybeT)  #108 (line in Coconut source)

__all__ = ["MaybeT", "asMaybeT", "runMaybeT", "hoistMaybe", "mapMaybeT", "maybeToExceptT", "exceptToMaybeT"]  #109 (line in Coconut source)
