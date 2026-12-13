#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6bc91caf

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from RWS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.RWS: the RWST monad transformer, which combines
ReaderT, WriterT, and StateT over an inner monad.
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)


class RWST(_coconut.collections.namedtuple("RWST", ('action',))):  #12 (line in Coconut source)
    """
    newtype RWST r w s m a = RWST {runRWST :: r -> s -> m (a, s, w)}
    -- RWST(func) wraps a function from an environment and a state to an
    --  inner monadic (result, new state, output) triple; binds are run by
    --  a loop, so long chains of binds run in constant stack space when
    --  the inner monad is pure or stack-safe itself
    """  #19 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('action',)  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #12 (line in Coconut source)

    @staticmethod  #20 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> RWST:  #21 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: pure((x, s, mempty)))  #21 (line in Coconut source)


    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> RWST:  #23 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda a: RWST(lambda r, s: pure((func(a), s, mempty))))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __bind__(self, func: T.Any) -> RWST:  #26 (line in Coconut source)
        return _coconut_tail_call(RWST, Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __fail__(msg: str) -> RWST:  #29 (line in Coconut source)
        from prelude.base.classes import fail  #30 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: fail(msg))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __lift__(m: T.Any) -> RWST:  #34 (line in Coconut source)
        return _coconut_tail_call(RWST, lambda r, s: fmap(lambda a: (a, s, mempty), m))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __liftIO__(io: T.Any) -> RWST:  #37 (line in Coconut source)
        return _coconut_tail_call(RWST.__lift__, liftIO(io))  #37 (line in Coconut source)


    def __repr__(self) -> str:  #39 (line in Coconut source)
        return "<RWST>"  #39 (line in Coconut source)



_nullRWST: RWST = RWST(lambda r, s: pure((None, s, mempty)))  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def asRWST(m: T.Any) -> RWST:  #45 (line in Coconut source)
    """
    asRWST :: RWST r w s m a -> RWST r w s m a
    -- resolves placeholders like pure(x) and lift(m) to RWST
    """  #49 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), m, _nullRWST)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asRWST)  #52 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def _run(m: RWST, r: T.Any, s: T.Any, w: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #53 (line in Coconut source)
    _coconut_match_to_0 = m.action  #54 (line in Coconut source)
    _coconut_match_check_0 = False  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        inner = _coconut_sentinel  #54 (line in Coconut source)
        cont = _coconut_sentinel  #54 (line in Coconut source)
    _coconut_match_temp_1 = Bind  #54 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #54 (line in Coconut source)
    _coconut_match_check_0 = True  #54 (line in Coconut source)
    if _coconut_match_check_0:  #54 (line in Coconut source)
        _coconut_match_check_0 = False  #54 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #54 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #54 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Bind)) and (_coconut.len(_coconut_match_to_0) >= 2):  #54 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_to_0[0]  #54 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_to_0[1]  #54 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_match_to_0) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 2  #54 (line in Coconut source)
                if _coconut_match_temp_2:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #54 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #54 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #54 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Bind)):  #54 (line in Coconut source)
                _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_check_0 = False  #54 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #54 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #54 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports 1)")  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)

                if not _coconut_match_check_0:  #54 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #54 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #54 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(Bind, '__match_args__', ())  # type: _coconut.typing.Any  #54 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #54 (line in Coconut source)
                            raise _coconut.TypeError("Bind.__match_args__ must be a tuple")  #54 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 2:  #54 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Bind' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #54 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #54 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[1], _coconut_sentinel)  #54 (line in Coconut source)
                        if (_coconut_match_temp_4 is not _coconut_sentinel) and (_coconut_match_temp_5 is not _coconut_sentinel):  #54 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_4  #54 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_5  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                    if _coconut_match_check_0:  #54 (line in Coconut source)
                        if _coconut_match_set_name_inner is not _coconut_sentinel:  #54 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #54 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #54 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #54 (line in Coconut source)




    if _coconut_match_check_0:  #54 (line in Coconut source)
        return _coconut_tail_call(_run, asRWST(inner), r, s, w, (cont, conts))  #55 (line in Coconut source)
    result = m.action(r, s)  #56 (line in Coconut source)
    if not conts:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, s2, mappend(w, w2))) for [a, s2, w2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
        else:  #58 (line in Coconut source)
            @_coconut_mark_as_match  #58 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                _coconut_match_check_1 = False  #58 (line in Coconut source)
                _coconut_match_temp_6 = False  #58 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #58 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #58 (line in Coconut source)
                _coconut_match_set_name_w2 = _coconut_sentinel  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    a = _coconut_sentinel  #58 (line in Coconut source)
                    s2 = _coconut_sentinel  #58 (line in Coconut source)
                    w2 = _coconut_sentinel  #58 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #58 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #58 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #58 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #58 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #58 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #58 (line in Coconut source)
                        _coconut_match_set_name_w2 = _coconut_match_args[0][2]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_1 = True  #58 (line in Coconut source)
                if _coconut_match_check_1:  #58 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #58 (line in Coconut source)
                        a = _coconut_match_set_name_a  #58 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #58 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #58 (line in Coconut source)
                    if _coconut_match_set_name_w2 is not _coconut_sentinel:  #58 (line in Coconut source)
                        w2 = _coconut_match_set_name_w2  #58 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_6):  #58 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, s2, w2)) => (a, s2, mappend(w, w2))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                if _coconut_match_check_1 is False:  #58 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return fmap((def ((a, s2, w2)) => (a, s2, mappend(w, w2))), result)', _coconut_match_args)  #58 (line in Coconut source)
                return (a, s2, mappend(w, w2))  #58 (line in Coconut source)

        return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((a, s2, mappend(w, w2))) for [a, s2, w2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #58 (line in Coconut source)
    next_cont, rest = conts  #59 (line in Coconut source)
    _coconut_match_to_1 = result  #60 (line in Coconut source)
    _coconut_match_check_2 = False  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        a = _coconut_sentinel  #60 (line in Coconut source)
        new_s = _coconut_sentinel  #60 (line in Coconut source)
        new_w = _coconut_sentinel  #60 (line in Coconut source)
    _coconut_match_temp_8 = Pure  #60 (line in Coconut source)
    _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #60 (line in Coconut source)
    _coconut_match_check_2 = True  #60 (line in Coconut source)
    _coconut_match_temp_16 = False  #60 (line in Coconut source)
    _coconut_match_temp_17 = False  #60 (line in Coconut source)
    if _coconut_match_check_2:  #60 (line in Coconut source)
        _coconut_match_check_2 = False  #60 (line in Coconut source)
        if not _coconut_match_check_2 and not TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_temp_10 = False  #60 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #60 (line in Coconut source)
            _coconut_match_set_name_new_w = _coconut_sentinel  #60 (line in Coconut source)
            if (_coconut_match_temp_7) and (_coconut.isinstance(_coconut_match_to_1, Pure)) and (_coconut.len(_coconut_match_to_1) >= 1):  #60 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_to_1  #60 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_9[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_9[0]) == 3):  #60 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_9[0], _coconut.str_like_types)  #60 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_9[0][0]  #60 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_9[0][1]  #60 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_match_temp_9[0][2]  #60 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.len(_coconut_match_temp_9) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_9, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_9, "__match_args__")))) if _coconut.hasattr(_coconut_match_temp_9, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #60 (line in Coconut source)
                    if _coconut_match_temp_11:  #60 (line in Coconut source)
                        _coconut_match_check_2 = True  #60 (line in Coconut source)
            if _coconut_match_check_2:  #60 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                    a = _coconut_match_set_name_a  #60 (line in Coconut source)
                if _coconut_match_set_name_new_s is not _coconut_sentinel:  #60 (line in Coconut source)
                    new_s = _coconut_match_set_name_new_s  #60 (line in Coconut source)
                if _coconut_match_set_name_new_w is not _coconut_sentinel:  #60 (line in Coconut source)
                    new_w = _coconut_match_set_name_new_w  #60 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_10):  #60 (line in Coconut source)
                _coconut_match_temp_16 = True  #60 (line in Coconut source)

        if not _coconut_match_check_2:  #60 (line in Coconut source)
            if (not _coconut_match_temp_7) and (_coconut.isinstance(_coconut_match_to_1, Pure)):  #60 (line in Coconut source)
                _coconut_match_check_2 = True  #60 (line in Coconut source)
            _coconut_match_temp_18 = False  #60 (line in Coconut source)
            _coconut_match_temp_19 = False  #60 (line in Coconut source)
            if _coconut_match_check_2:  #60 (line in Coconut source)
                _coconut_match_check_2 = False  #60 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_temp_12 = False  #60 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_sentinel  #60 (line in Coconut source)
                    if (_coconut_type(_coconut_match_to_1) in _coconut_self_match_types) and (_coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_to_1) == 3):  #60 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)  #60 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_to_1[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_new_s = _coconut_match_to_1[1]  #60 (line in Coconut source)
                        _coconut_match_set_name_new_w = _coconut_match_to_1[2]  #60 (line in Coconut source)
                        _coconut_match_check_2 = True  #60 (line in Coconut source)
                    if _coconut_match_check_2:  #60 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                            a = _coconut_match_set_name_a  #60 (line in Coconut source)
                        if _coconut_match_set_name_new_s is not _coconut_sentinel:  #60 (line in Coconut source)
                            new_s = _coconut_match_set_name_new_s  #60 (line in Coconut source)
                        if _coconut_match_set_name_new_w is not _coconut_sentinel:  #60 (line in Coconut source)
                            new_w = _coconut_match_set_name_new_w  #60 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_12):  #60 (line in Coconut source)
                        _coconut_match_temp_18 = True  #60 (line in Coconut source)

                if not _coconut_match_check_2:  #60 (line in Coconut source)
                    _coconut_match_temp_15 = False  #60 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_new_w = _coconut_sentinel  #60 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_1) in _coconut_self_match_types:  #60 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut.getattr(Pure, '__match_args__', ())  # type: _coconut.typing.Any  #60 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #60 (line in Coconut source)
                            raise _coconut.TypeError("Pure.__match_args__ must be a tuple")  #60 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_13) < 1:  #60 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Pure' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #60 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_to_1, _coconut_match_temp_13[0], _coconut_sentinel)  #60 (line in Coconut source)
                        if (_coconut_match_temp_14 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_temp_14) == 3):  #60 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)  #60 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_14[0]  #60 (line in Coconut source)
                            _coconut_match_set_name_new_s = _coconut_match_temp_14[1]  #60 (line in Coconut source)
                            _coconut_match_set_name_new_w = _coconut_match_temp_14[2]  #60 (line in Coconut source)
                            _coconut_match_check_2 = True  #60 (line in Coconut source)
                    if _coconut_match_check_2:  #60 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                            a = _coconut_match_set_name_a  #60 (line in Coconut source)
                        if _coconut_match_set_name_new_s is not _coconut_sentinel:  #60 (line in Coconut source)
                            new_s = _coconut_match_set_name_new_s  #60 (line in Coconut source)
                        if _coconut_match_set_name_new_w is not _coconut_sentinel:  #60 (line in Coconut source)
                            new_w = _coconut_match_set_name_new_w  #60 (line in Coconut source)
                    if _coconut_match_check_2 and (_coconut_match_temp_15):  #60 (line in Coconut source)
                        _coconut_match_temp_19 = True  #60 (line in Coconut source)


            if _coconut_match_check_2 and (_coconut_match_temp_18 or _coconut_match_temp_19):  #60 (line in Coconut source)
                _coconut_match_temp_17 = True  #60 (line in Coconut source)


    if _coconut_match_check_2 and (_coconut_match_temp_16 or _coconut_match_temp_17):  #60 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, new_s, new_w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
    if _coconut_match_check_2:  #60 (line in Coconut source)
        return _coconut_tail_call(_run, asRWST(next_cont(a)), r, new_s, mappend(w, new_w), rest)  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_mark_as_match  #62 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        _coconut_match_check_3 = False  #62 (line in Coconut source)
        _coconut_match_temp_20 = False  #62 (line in Coconut source)
        _coconut_match_set_name_a2 = _coconut_sentinel  #62 (line in Coconut source)
        _coconut_match_set_name_s3 = _coconut_sentinel  #62 (line in Coconut source)
        _coconut_match_set_name_w3 = _coconut_sentinel  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            a2 = _coconut_sentinel  #62 (line in Coconut source)
            s3 = _coconut_sentinel  #62 (line in Coconut source)
            w3 = _coconut_sentinel  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #62 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #62 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #62 (line in Coconut source)
        if _coconut.len(_coconut_match_args) == 1:  #62 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #62 (line in Coconut source)
                _coconut_match_temp_20 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #62 (line in Coconut source)
                _coconut_match_set_name_a2 = _coconut_match_args[0][0]  #62 (line in Coconut source)
                _coconut_match_set_name_s3 = _coconut_match_args[0][1]  #62 (line in Coconut source)
                _coconut_match_set_name_w3 = _coconut_match_args[0][2]  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_3 = True  #62 (line in Coconut source)
        if _coconut_match_check_3:  #62 (line in Coconut source)
            if _coconut_match_set_name_a2 is not _coconut_sentinel:  #62 (line in Coconut source)
                a2 = _coconut_match_set_name_a2  #62 (line in Coconut source)
            if _coconut_match_set_name_s3 is not _coconut_sentinel:  #62 (line in Coconut source)
                s3 = _coconut_match_set_name_s3  #62 (line in Coconut source)
            if _coconut_match_set_name_w3 is not _coconut_sentinel:  #62 (line in Coconut source)
                w3 = _coconut_match_set_name_w3  #62 (line in Coconut source)
        if _coconut_match_check_3 and (_coconut_match_temp_20):  #62 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, s3, w3)) => _run(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #62 (line in Coconut source)
        if _coconut_match_check_3 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('return result `bind` (def ((a2, s3, w3)) => _run(asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest))', _coconut_match_args)  #62 (line in Coconut source)
        return _coconut_tail_call(_run, asRWST(next_cont(a2)), r, s3, mappend(w, w3), rest)  #62 (line in Coconut source)

    return _coconut_tail_call((bind), result, (_coconut_lambda_1))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #64 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def runRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #65 (line in Coconut source)
    """
    runRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (a, s, w)
    """  #68 (line in Coconut source)
    return _coconut_tail_call(_run, asRWST(m), r, s, mempty, ())  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWST)  #71 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def evalRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    evalRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (a, w)
    """  #75 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, w)) for [a, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        @_coconut_mark_as_match  #76 (line in Coconut source)
        def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
            _coconut_match_check_4 = False  #76 (line in Coconut source)
            _coconut_match_temp_21 = False  #76 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                a = _coconut_sentinel  #76 (line in Coconut source)
                w = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #76 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #76 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #76 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #76 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #76 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #76 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0][0]  #76 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0][2]  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_4 = True  #76 (line in Coconut source)
            if _coconut_match_check_4:  #76 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                    a = _coconut_match_set_name_a  #76 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #76 (line in Coconut source)
                    w = _coconut_match_set_name_w  #76 (line in Coconut source)
            if _coconut_match_check_4 and (_coconut_match_temp_21):  #76 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((a, _, w)) => (a, w)), runRWST(m, r, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
            if _coconut_match_check_4 is False:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((a, _, w)) => (a, w)), runRWST(m, r, s))', _coconut_match_args)  #76 (line in Coconut source)
            return (a, w)  #76 (line in Coconut source)

    return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((a, w)) for [a, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), runRWST(m, r, s))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWST)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def execRWST(m: T.Any, r: T.Any, s: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    execRWST :: (Monoid w, Monad m) => RWST r w s m a -> r -> s -> m (s, w)
    """  #82 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_mark_as_match  #83 (line in Coconut source)
        def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
            _coconut_match_check_5 = False  #83 (line in Coconut source)
            _coconut_match_temp_22 = False  #83 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                s2 = _coconut_sentinel  #83 (line in Coconut source)
                w = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #83 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #83 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #83 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #83 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_args[0][2]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_5 = True  #83 (line in Coconut source)
            if _coconut_match_check_5:  #83 (line in Coconut source)
                if _coconut_match_set_name_s2 is not _coconut_sentinel:  #83 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #83 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #83 (line in Coconut source)
                    w = _coconut_match_set_name_w  #83 (line in Coconut source)
            if _coconut_match_check_5 and (_coconut_match_temp_22):  #83 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap((def ((_, s2, w)) => (s2, w)), runRWST(m, r, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #83 (line in Coconut source)
            if _coconut_match_check_5 is False:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap((def ((_, s2, w)) => (s2, w)), runRWST(m, r, s))', _coconut_match_args)  #83 (line in Coconut source)
            return (s2, w)  #83 (line in Coconut source)

    return _coconut_tail_call(fmap, (((lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), runRWST(m, r, s))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWST)  #85 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def rws(func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any, T.Any])]) -> RWST:  #86 (line in Coconut source)
    """
    rws :: (Monoid w, Monad m) => (r -> s -> (a, s, w)) -> RWST r w s m a
    """  #89 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure(func(r, s)))  #90 (line in Coconut source)


# Reader operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rws)  #: ask :: (Monoid w, Monad m) => RWST r w s m r  #95 (line in Coconut source)

ask: RWST = RWST(lambda r, s: pure((r, s, mempty)))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RWST:  #99 (line in Coconut source)
    """
    asks :: (Monoid w, Monad m) => (r -> a) -> RWST r w s m a
    """  #102 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure((func(r), s, mempty)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #105 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #106 (line in Coconut source)
    """
    local :: (r -> r) -> RWST r w s m a -> RWST r w s m a
    """  #109 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: runRWST(m, func(r), s))  #110 (line in Coconut source)


# Writer operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #115 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def tell(w: T.Any) -> RWST:  #116 (line in Coconut source)
    """
    tell :: Monad m => w -> RWST r w s m ()
    """  #119 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure(((), s, w)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #122 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def listen(m: T.Any) -> RWST:  #123 (line in Coconut source)
    """
    listen :: Monad m => RWST r w s m a -> RWST r w s m (a, w)
    """  #126 (line in Coconut source)
    def _coconut_lambda_builder_0(r, s, **_coconut_other_locals):  #127 (line in Coconut source)
        del _coconut_other_locals  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(((a, w), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #127 (line in Coconut source)
        else:  #127 (line in Coconut source)
            @_coconut_mark_as_match  #127 (line in Coconut source)
            def _coconut_lambda_4(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
                _coconut_match_check_6 = False  #127 (line in Coconut source)
                _coconut_match_temp_23 = False  #127 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #127 (line in Coconut source)
                if TYPE_CHECKING:  #127 (line in Coconut source)
                    a = _coconut_sentinel  #127 (line in Coconut source)
                    s2 = _coconut_sentinel  #127 (line in Coconut source)
                    w = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #127 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #127 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #127 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #127 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #127 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #127 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #127 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #127 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0][2]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_6 = True  #127 (line in Coconut source)
                if _coconut_match_check_6:  #127 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #127 (line in Coconut source)
                        a = _coconut_match_set_name_a  #127 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #127 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #127 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #127 (line in Coconut source)
                        w = _coconut_match_set_name_w  #127 (line in Coconut source)
                if _coconut_match_check_6 and (_coconut_match_temp_23):  #127 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => ((a, w), s2, w)), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #127 (line in Coconut source)
                if _coconut_match_check_6 is False:  #127 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => ((a, w), s2, w)), runRWST(m, r, s)))', _coconut_match_args)  #127 (line in Coconut source)
                return ((a, w), s2, w)  #127 (line in Coconut source)

        return _coconut_lambda_4  #127 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([(((a, w), s2, w)) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(**_coconut.locals()))), runRWST(m, r, s)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #129 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> RWST:  #130 (line in Coconut source)
    """
    censor :: Monad m => (w -> w) -> RWST r w s m a -> RWST r w s m a
    """  #133 (line in Coconut source)
    def _coconut_lambda_builder_1(r, s, **_coconut_other_locals):  #134 (line in Coconut source)
        del _coconut_other_locals  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
        else:  #134 (line in Coconut source)
            @_coconut_mark_as_match  #134 (line in Coconut source)
            def _coconut_lambda_5(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
                _coconut_match_check_7 = False  #134 (line in Coconut source)
                _coconut_match_temp_24 = False  #134 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #134 (line in Coconut source)
                if TYPE_CHECKING:  #134 (line in Coconut source)
                    a = _coconut_sentinel  #134 (line in Coconut source)
                    s2 = _coconut_sentinel  #134 (line in Coconut source)
                    w = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #134 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #134 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #134 (line in Coconut source)
                if _coconut.len(_coconut_match_args) == 1:  #134 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 3):  #134 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #134 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0][0]  #134 (line in Coconut source)
                        _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #134 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_args[0][2]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_7 = True  #134 (line in Coconut source)
                if _coconut_match_check_7:  #134 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #134 (line in Coconut source)
                        a = _coconut_match_set_name_a  #134 (line in Coconut source)
                    if _coconut_match_set_name_s2 is not _coconut_sentinel:  #134 (line in Coconut source)
                        s2 = _coconut_match_set_name_s2  #134 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #134 (line in Coconut source)
                        w = _coconut_match_set_name_w  #134 (line in Coconut source)
                if _coconut_match_check_7 and (_coconut_match_temp_24):  #134 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => fmap((def ((a, s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)
                if _coconut_match_check_7 is False:  #134 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RWST((r, s) => fmap((def ((a, s2, w)) => (a, s2, func(w))), runRWST(m, r, s)))', _coconut_match_args)  #134 (line in Coconut source)
                return (a, s2, func(w))  #134 (line in Coconut source)

        return _coconut_lambda_5  #134 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: fmap((((lambda _coconut_lambda_arg_0: ([((a, s2, func(w))) for [a, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(**_coconut.locals()))), runRWST(m, r, s)))  #134 (line in Coconut source)


# State operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #: get :: (Monoid w, Monad m) => RWST r w s m s  #139 (line in Coconut source)

get: RWST = RWST(lambda r, s: pure((s, s, mempty)))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def put(s: T.Any) -> RWST:  #143 (line in Coconut source)
    """
    put :: (Monoid w, Monad m) => s -> RWST r w s m ()
    """  #146 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, _: pure(((), s, mempty)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #149 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RWST:  #150 (line in Coconut source)
    """
    modify :: (Monoid w, Monad m) => (s -> s) -> RWST r w s m ()
    """  #153 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure(((), func(s), mempty)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #156 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[T.Any], T.Any]) -> RWST:  #157 (line in Coconut source)
    """
    gets :: (Monoid w, Monad m) => (s -> a) -> RWST r w s m a
    """  #160 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: pure((func(s), s, mempty)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #163 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def state(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> RWST:  #164 (line in Coconut source)
    """
    state :: (Monoid w, Monad m) => (s -> (a, s)) -> RWST r w s m a
    """  #167 (line in Coconut source)
    def _coconut_lambda_builder_2(r, s, **_coconut_other_locals):  #168 (line in Coconut source)
        del _coconut_other_locals  #168 (line in Coconut source)
        @_coconut_tco  #168 (line in Coconut source)
        @_coconut_mark_as_match  #168 (line in Coconut source)
        def _coconut_lambda_6(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
            _coconut_match_check_8 = False  #168 (line in Coconut source)
            _coconut_match_temp_25 = False  #168 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #168 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_sentinel  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                a = _coconut_sentinel  #168 (line in Coconut source)
                s2 = _coconut_sentinel  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #168 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #168 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #168 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #168 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) and (_coconut.len(_coconut_match_args[0]) == 2):  #168 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #168 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0][0]  #168 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_args[0][1]  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_8 = True  #168 (line in Coconut source)
            if _coconut_match_check_8:  #168 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #168 (line in Coconut source)
                    a = _coconut_match_set_name_a  #168 (line in Coconut source)
                if _coconut_match_set_name_s2 is not _coconut_sentinel:  #168 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #168 (line in Coconut source)
            if _coconut_match_check_8 and (_coconut_match_temp_25):  #168 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RWST((r, s) => (func(s) |> (def ((a, s2)) => pure((a, s2, mempty)))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)
            if _coconut_match_check_8 is False:  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('RWST((r, s) => (func(s) |> (def ((a, s2)) => pure((a, s2, mempty)))))', _coconut_match_args)  #168 (line in Coconut source)
            return _coconut_tail_call(pure, (a, s2, mempty))  #168 (line in Coconut source)

        return _coconut_lambda_6  #168 (line in Coconut source)
    return _coconut_tail_call(RWST, lambda r, s: (((_coconut_lambda_builder_2(**_coconut.locals())))(func(s))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #170 (line in Coconut source)

__all__ = ["RWST", "asRWST", "runRWST", "evalRWST", "execRWST", "rws", "ask", "asks", "local", "tell", "listen", "censor", "get", "put", "modify", "gets", "state"]  #171 (line in Coconut source)
