#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13501e4a

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Accum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Accum: the AccumT monad transformer, a writer that can
read what has been written so far (or a state that only grows): look gives
the history, and add appends to it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #13 (line in Coconut source)


class AccumT(_coconut.collections.namedtuple("AccumT", ('action',)), Monadic[T.Any]):  #16 (line in Coconut source)
    """
    newtype AccumT w m a = AccumT (w -> m (a, w))
    -- AccumT(func) wraps a function from the history to an inner monadic
    --  (result, what to add to the history) pair; binds are run by a loop,
    --  so long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself (like IO)
    """  #23 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('action',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __pure__(x: T.Any) -> AccumT:  #25 (line in Coconut source)
        return AccumT(lambda _: pure((x, mempty)))  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> AccumT:  #27 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: AccumT.__pure__(func(a)))  #27 (line in Coconut source)


    def __bind__(self, func: T.Any) -> AccumT:  #29 (line in Coconut source)
        return AccumT(Bind(self, func))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __fail__(msg: str) -> AccumT:  #32 (line in Coconut source)
        from prelude.base.classes import fail  #33 (line in Coconut source)
        return AccumT(lambda _: fail(msg))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    def __empty__() -> AccumT:  #37 (line in Coconut source)
        return AccumT(lambda _: empty)  #37 (line in Coconut source)


    def __alt__(self, other: AccumT) -> AccumT:  #39 (line in Coconut source)
        return AccumT(lambda w: alt(runAccumT(self, w), runAccumT(other, w)))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __lift__(m: T.Any) -> AccumT:  #42 (line in Coconut source)
        return AccumT(lambda _: fmap(lambda a: (a, mempty), m))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __liftIO__(io: T.Any) -> AccumT:  #45 (line in Coconut source)
        return _coconut_tail_call_of(AccumT.__lift__)(liftIO(io))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __accum__(func: T.Any) -> AccumT:  #48 (line in Coconut source)
        return AccumT(_coconut_base_compose(func, (pure, 0, False)))  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __controlT__(func: T.Any) -> AccumT:  #51 (line in Coconut source)
        return AccumT(lambda w: func(_coconut_complex_partial(runAccumT, {1: w}, 2, ())))  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<AccumT>"  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

_nullAccumT: AccumT = AccumT.__pure__(None)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def asAccumT(m: T.Any) -> AccumT:  #62 (line in Coconut source)
    """
    asAccumT :: AccumT w m a -> AccumT w m a
    -- resolves placeholders like pure(x) and lift(m) to AccumT
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullAccumT)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asAccumT)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _run(m: AccumT, history: T.Any, added: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #70 (line in Coconut source)
    while True:  #70 (line in Coconut source)
        _coconut_match_to_0 = m.action  #71 (line in Coconut source)
        _coconut_match_check_0 = False  #71 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #71 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            inner = _coconut_sentinel  #71 (line in Coconut source)
            cont = _coconut_sentinel  #71 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #71 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  #71 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #71 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #71 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #71 (line in Coconut source)
                _coconut_match_check_0 = True  #71 (line in Coconut source)
        if _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_set_name_inner is not _coconut_sentinel:  #71 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #71 (line in Coconut source)
            if _coconut_match_set_name_cont is not _coconut_sentinel:  #71 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #71 (line in Coconut source)
        if _coconut_match_check_0:  #71 (line in Coconut source)
            try:  #72 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #72 (line in Coconut source)
            except _coconut.NameError:  #72 (line in Coconut source)
                _coconut_tre_check_0 = False  #72 (line in Coconut source)
            if _coconut_tre_check_0:  #72 (line in Coconut source)
                (m, history, added, conts,) = (asAccumT(inner), history, added, (cont, conts),)  #72 (line in Coconut source)
                continue  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asAccumT(inner), history, added, (cont, conts))  #72 (line in Coconut source)

        result = m.action(history)  #73 (line in Coconut source)
        if not conts:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((a, mappend(added, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #75 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
                    _coconut_match_check_1 = False  #75 (line in Coconut source)
                    _coconut_match_temp_1 = False  #75 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #75 (line in Coconut source)
                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        a = _coconut_sentinel  #75 (line in Coconut source)
                        w = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error()  #75 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #75 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #75 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)  #75 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #75 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_2[1]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_1 = True  #75 (line in Coconut source)
                    if _coconut_match_check_1:  #75 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #75 (line in Coconut source)
                            a = _coconut_match_set_name_a  #75 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #75 (line in Coconut source)
                            w = _coconut_match_set_name_w  #75 (line in Coconut source)
                    if _coconut_match_check_1 and (_coconut_match_temp_1):  #75 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return fmap((def ((a, w)) => (a, mappend(added, w))), result)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #75 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return fmap((def ((a, w)) => (a, mappend(added, w))), result)', _coconut_match_args)  #75 (line in Coconut source)
                    return (a, mappend(added, w))  #75 (line in Coconut source)

            return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((a, mappend(added, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), result)  #75 (line in Coconut source)
        next_cont, rest = conts  #76 (line in Coconut source)
        _coconut_match_to_1 = result  #77 (line in Coconut source)
        _coconut_match_check_2 = False  #77 (line in Coconut source)
        _coconut_match_temp_3 = False  #77 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #77 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_sentinel  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            a = _coconut_sentinel  #77 (line in Coconut source)
            w = _coconut_sentinel  #77 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #77 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  #77 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #77 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_temp_4[0]  #77 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #77 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #77 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_5[1]  #77 (line in Coconut source)
                    _coconut_match_check_2 = True  #77 (line in Coconut source)
        if _coconut_match_check_2:  #77 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #77 (line in Coconut source)
                a = _coconut_match_set_name_a  #77 (line in Coconut source)
            if _coconut_match_set_name_w is not _coconut_sentinel:  #77 (line in Coconut source)
                w = _coconut_match_set_name_w  #77 (line in Coconut source)
        if _coconut_match_check_2 and (_coconut_match_temp_3):  #77 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match Pure((a, w)) in result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)
        if _coconut_match_check_2:  #77 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asAccumT(next_cont(a)), mappend(history, w), mappend(added, w), rest)  #78 (line in Coconut source)
        @_coconut_tco  #79 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #79 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
            _coconut_match_check_3 = False  #79 (line in Coconut source)
            _coconut_match_temp_6 = False  #79 (line in Coconut source)
            _coconut_match_set_name_a2 = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_match_set_name_w2 = _coconut_sentinel  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                a2 = _coconut_sentinel  #79 (line in Coconut source)
                w2 = _coconut_sentinel  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #79 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #79 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #79 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)  #79 (line in Coconut source)
                    _coconut_match_set_name_a2 = _coconut_match_temp_7[0]  #79 (line in Coconut source)
                    _coconut_match_set_name_w2 = _coconut_match_temp_7[1]  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_3 = True  #79 (line in Coconut source)
            if _coconut_match_check_3:  #79 (line in Coconut source)
                if _coconut_match_set_name_a2 is not _coconut_sentinel:  #79 (line in Coconut source)
                    a2 = _coconut_match_set_name_a2  #79 (line in Coconut source)
                if _coconut_match_set_name_w2 is not _coconut_sentinel:  #79 (line in Coconut source)
                    w2 = _coconut_match_set_name_w2  #79 (line in Coconut source)
            if _coconut_match_check_3 and (_coconut_match_temp_6):  #79 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return result `bind` (def ((a2, w2)) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
            if _coconut_match_check_3 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('return result `bind` (def ((a2, w2)) =>', _coconut_match_args)  #79 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asAccumT(next_cont(a2)), mappend(history, w2), mappend(added, w2), rest)  #79 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (_coconut_lambda_1))  #79 (line in Coconut source)
        return None  #70 (line in Coconut source)


_coconut_recursive_func_0 = _run  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #70 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def runAccumT(m: T.Any, w: T.Any) -> T.Any:  #83 (line in Coconut source)
    """
    runAccumT :: AccumT w m a -> w -> m (a, w)
    -- given the initial history, the result and what was added to it
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asAccumT(m), w, mempty, ())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAccumT)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def execAccumT(m: T.Any, w: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    execAccumT :: Monad m => AccumT w m a -> w -> m w
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), runAccumT(m, w))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAccumT)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def evalAccumT(m: T.Any, w: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    evalAccumT :: (Monad m, Monoid w) => AccumT w m a -> w -> m a
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), runAccumT(m, w))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAccumT)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def runAccum(m: T.Any, w: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #105 (line in Coconut source)
    """
    runAccum :: Accum w a -> w -> (a, w)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runAccumT(m, w))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAccum)  #105 (line in Coconut source)


def execAccum(m: T.Any, w: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    execAccum :: Accum w a -> w -> w
    """  #115 (line in Coconut source)
    return runAccum(m, w)[1]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execAccum)  #112 (line in Coconut source)


def evalAccum(m: T.Any, w: T.Any) -> T.Any:  #119 (line in Coconut source)
    """
    evalAccum :: Monoid w => Accum w a -> w -> a
    """  #122 (line in Coconut source)
    return runAccum(m, w)[0]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalAccum)  #119 (line in Coconut source)


def mapAccumT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> AccumT:  #126 (line in Coconut source)
    """
    mapAccumT :: (m (a, w) -> n (b, w)) -> AccumT w m a -> AccumT w n b
    """  #129 (line in Coconut source)
    return AccumT(lambda w: func(runAccumT(m, w)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumT)  #126 (line in Coconut source)


def accum(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> AccumT:  #133 (line in Coconut source)
    """
    accum :: Monad m => (w -> (a, w)) -> AccumT w m a
    """  #136 (line in Coconut source)
    return AccumT(_coconut_base_compose(func, (pure, 0, False)))  #137 (line in Coconut source)


#: look :: (Monoid w, Monad m) => AccumT w m w
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #133 (line in Coconut source)


look: AccumT = AccumT(lambda w: pure((w, mempty)))  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


def looks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> AccumT:  #144 (line in Coconut source)
    """
    looks :: (Monoid w, Monad m) => (w -> a) -> AccumT w m a
    """  #147 (line in Coconut source)
    return AccumT(lambda w: pure((func(w), mempty)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks)  #144 (line in Coconut source)


def add(w: T.Any) -> AccumT:  #151 (line in Coconut source)
    """
    add :: Monad m => w -> AccumT w m ()
    """  #154 (line in Coconut source)
    return AccumT(lambda _: pure(((), w)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #151 (line in Coconut source)


def readerToAccumT(m: T.Any) -> AccumT:  #158 (line in Coconut source)
    """
    readerToAccumT :: (Functor m, Monoid w) => ReaderT w m a -> AccumT w m a
    """  #161 (line in Coconut source)
    from prelude.Control.Monad.Trans.Reader import runReaderT  #162 (line in Coconut source)
    return AccumT(lambda w: fmap(lambda a: (a, mempty), runReaderT(m, w)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerToAccumT)  #158 (line in Coconut source)


def writerToAccumT(m: T.Any) -> AccumT:  #166 (line in Coconut source)
    """
    writerToAccumT :: WriterT w m a -> AccumT w m a
    """  #169 (line in Coconut source)
    from prelude.Control.Monad.Trans.Writer import runWriterT  #170 (line in Coconut source)
    return AccumT(lambda _: runWriterT(m))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerToAccumT)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def accumToStateT(m: T.Any) -> T.Any:  #174 (line in Coconut source)
    """
    accumToStateT :: (Functor m, Monoid s) => AccumT s m a -> StateT s m a
    """  #177 (line in Coconut source)
    from prelude.Control.Monad.Trans.State import StateT  #178 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #179 (line in Coconut source)
        else:  #179 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #179 (line in Coconut source)
            except _coconut.NameError: pass  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((a, mappend(s, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #179 (line in Coconut source)
        else:  #179 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #179 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
                _coconut_match_check_4 = False  #179 (line in Coconut source)
                _coconut_match_temp_8 = False  #179 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    a = _coconut_sentinel  #179 (line in Coconut source)
                    w = _coconut_sentinel  #179 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #179 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #179 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #179 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #179 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)  #179 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_9[1]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #179 (line in Coconut source)
                        a = _coconut_match_set_name_a  #179 (line in Coconut source)
                    if _coconut_match_set_name_w is not _coconut_sentinel:  #179 (line in Coconut source)
                        w = _coconut_match_set_name_w  #179 (line in Coconut source)
                if _coconut_match_check_4 and (_coconut_match_temp_8):  #179 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'StateT(s => fmap((def ((a, w)) => (a, mappend(s, w))), runAccumT(m, s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)
                if _coconut_match_check_4 is False:  #179 (line in Coconut source)
                    raise _coconut_FunctionMatchError('StateT(s => fmap((def ((a, w)) => (a, mappend(s, w))), runAccumT(m, s)))', _coconut_match_args)  #179 (line in Coconut source)
                return (a, mappend(s, w))  #179 (line in Coconut source)

        return _coconut_lambda_2  #179 (line in Coconut source)
    return _coconut_tail_call_of(StateT)(lambda s: fmap((((lambda _coconut_lambda_arg_0: ([((a, mappend(s, w))) for [a, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, ))))), runAccumT(m, s)))  #179 (line in Coconut source)


#: Accum w is AccumT w Identity
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumToStateT)  #174 (line in Coconut source)


Accum = AccumT  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], (_coconut.typing.Tuple[T.Any, T.Any])], m: T.Any) -> AccumT:  #186 (line in Coconut source)
    """
    mapAccum :: ((a, w) -> (b, w)) -> Accum w a -> Accum w b
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #190 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (AccumT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #186 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, AccumT)  #197 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (AccumT m) a
liftCatch = _coconut_partial(_lift_catch, AccumT)  #200 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (AccumT m) a
liftListen = _coconut_partial(_lift_listen, AccumT)  #203 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (AccumT m) a
liftPass = _coconut_partial(_lift_pass, AccumT)  #206 (line in Coconut source)


__all__ = ["AccumT", "asAccumT", "runAccumT", "execAccumT", "evalAccumT", "runAccum", "execAccum", "evalAccum", "mapAccumT", "accum", "look", "looks", "add", "readerToAccumT", "writerToAccumT", "accumToStateT", "Accum", "mapAccum", "liftCallCC", "liftCatch", "liftListen", "liftPass"]  #209 (line in Coconut source)
