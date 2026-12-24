#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfae0631

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Control/Lens/Zoom.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Zoom: running an action on part of a state or an environment.

    # adds 1 to the first half of a state that's a pair
    zoom(_1, modify((.+1)))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)
from prelude.base.classes import Polymorphic  #10 (line in Coconut source)
from prelude.base.classes import ByType  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #12 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Getter  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #14 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #15 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #16 (line in Coconut source)
from prelude.Control.Monad.State import State  #17 (line in Coconut source)
from prelude.Control.Monad.State import runState  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import StateOp  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #21 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #21 (line in Coconut source)


class _Focusing(_coconut.typing.NamedTuple("_Focusing", [("unfocus", 'T.Any')])):  #24 (line in Coconut source)
    """An action in the inner monad that gives a (result, part of the new state) pair."""  #25 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('unfocus',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        unfocus: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unfocus,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> _Focusing:  #27 (line in Coconut source)
        if TYPE_CHECKING:  #27 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((res, func(x))) for [res, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #27 (line in Coconut source)
        else:  #27 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #27 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
                _coconut_match_check_0 = False  #27 (line in Coconut source)
                if TYPE_CHECKING:  #27 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_sentinel  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #27 (line in Coconut source)
                    res = _coconut_sentinel  #27 (line in Coconut source)
                    x = _coconut_sentinel  #27 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #27 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #27 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
                if _coconut_match_args_len == 1:  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #27 (line in Coconut source)
                        _coconut_match_set_name_res = _coconut_match_temp_0[0]  #27 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[1]  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    res = _coconut_match_set_name_res  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #27 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def __fmap__(self, func: T.Any) -> _Focusing = _Focusing(self.unfocus |> fmap$(def ((res, x)) => (res, func(x))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #27 (line in Coconut source)
                if _coconut_match_check_0 is False:  #27 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def __fmap__(self, func: T.Any) -> _Focusing = _Focusing(self.unfocus |> fmap$(def ((res, x)) => (res, func(x))))', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)
                return (res, func(x))  #27 (line in Coconut source)

        return _Focusing((fmap)(((lambda _coconut_lambda_arg_0: ([((res, func(x))) for [res, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), self.unfocus))  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    def __pure__(x: T.Any) -> _Focusing:  #30 (line in Coconut source)
        return _Focusing(pure((mempty, x)))  #30 (line in Coconut source)


    def __ap__(self, other: _Focusing) -> _Focusing:  #32 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((mappend(r1, r2), func(x))) for [r1, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [r2, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #33 (line in Coconut source)
        else:  #33 (line in Coconut source)
            @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #33 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
                _coconut_match_check_1 = False  #33 (line in Coconut source)
                if TYPE_CHECKING:  #33 (line in Coconut source)
                    _coconut_match_set_name_r1 = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #33 (line in Coconut source)
                    r1 = _coconut_sentinel  #33 (line in Coconut source)
                    func = _coconut_sentinel  #33 (line in Coconut source)
                    r2 = _coconut_sentinel  #33 (line in Coconut source)
                    x = _coconut_sentinel  #33 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
                if _coconut_match_args_len == 2:  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #33 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #33 (line in Coconut source)
                        _coconut_match_set_name_r1 = _coconut_match_temp_1[0]  #33 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1[1]  #33 (line in Coconut source)
                        _coconut_match_set_name_r2 = _coconut_match_temp_2[0]  #33 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[1]  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_1 = True  #33 (line in Coconut source)
                if _coconut_match_check_1:  #33 (line in Coconut source)
                    r1 = _coconut_match_set_name_r1  #33 (line in Coconut source)
                    func = _coconut_match_set_name_func  #33 (line in Coconut source)
                    r2 = _coconut_match_set_name_r2  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #33 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_Focusing(liftA2((def ((r1, func), (r2, x)) => (mappend(r1, r2), func(x))), self.unfocus, other.unfocus))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #33 (line in Coconut source)
                if _coconut_match_check_1 is False:  #33 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_Focusing(liftA2((def ((r1, func), (r2, x)) => (mappend(r1, r2), func(x))), self.unfocus, other.unfocus))', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)
                return (mappend(r1, r2), func(x))  #33 (line in Coconut source)

        return _Focusing(liftA2((((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((mappend(r1, r2), func(x))) for [r1, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [r2, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), self.unfocus, other.unfocus))  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unfocus',))  #33 (line in Coconut source)

def _focus(l: Traversal, run: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #36 (line in Coconut source)
    return ((asTypeOf)(applied(l, _coconut_base_compose(run, (_Focusing, 0, False)), s), _Focusing(None))).unfocus  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_focus)  #36 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def zoom(l: Traversal, m: T.Any) -> T.Any:  #40 (line in Coconut source)
        """
    zoom :: Zoom m n s t => Lens' t s -> m c -> n c
    -- runs an action whose state is one part of a larger state, in the
    --  larger state; through a traversal, it's run on every focus, in
    --  order, and the results are mappended
    """  #40 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, StateOp, 'StateOp', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        if _coconut.isinstance(m, StateOp):  #48 (line in Coconut source)
            func = _coconut.fields_of(StateOp)(m)[0]  #48 (line in Coconut source)
            return StateOp(lambda s: runIdentity(_focus(l, _coconut_base_compose(func, (Identity, 0, False)), s)))  #48 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #49 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_0):  #49 (line in Coconut source)
            _coconut_case_m_0 = m  #49 (line in Coconut source)
            return ByType("zoom", lambda example: zoom(l, (asTypeOf)(_coconut_case_m_0, example)))  #49 (line in Coconut source)
        _coconut_case_m_1 = m  #50 (line in Coconut source)
        if (defines)(_coconut_case_m_1, "__zoom__"):  #50 (line in Coconut source)
            return method(_coconut_case_m_1, "__zoom__")(l)  #50 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(State, _coconut.typing.cast(State, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #51 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_1):  #51 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #51 (line in Coconut source)
            return State(lambda s: runIdentity(_focus(l, _coconut_base_compose(_coconut_partial(runState, _coconut_case_m_2), (Identity, 0, False)), s)))  #51 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(StateT, _coconut.typing.cast(StateT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #52 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #52 (line in Coconut source)
            return StateT(lambda s: _focus(l, _coconut_partial(runStateT, _coconut_case_m_3), s))  #52 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(RWST, _coconut.typing.cast(RWST, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_3):  #53 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #53 (line in Coconut source)
            def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #57 (line in Coconut source)
                    except _coconut.NameError: pass  #57 (line in Coconut source)
                    try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #57 (line in Coconut source)
                    except _coconut.NameError: pass  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                        _coconut_match_check_2 = False  #57 (line in Coconut source)
                        if TYPE_CHECKING:  #57 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_sentinel  #57 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_sentinel  #57 (line in Coconut source)
                            x = _coconut_sentinel  #57 (line in Coconut source)
                            w = _coconut_sentinel  #57 (line in Coconut source)
                            new = _coconut_sentinel  #57 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_args[0]  #57 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #57 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_match_temp_3[1]  #57 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #57 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #57 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_4[1]  #57 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                        _coconut_match_check_2 = True  #57 (line in Coconut source)
                        if _coconut_match_check_2:  #57 (line in Coconut source)
                            x = _coconut_match_set_name_x  #57 (line in Coconut source)
                            w = _coconut_match_set_name_w  #57 (line in Coconut source)
                            new = _coconut_match_set_name_new  #57 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #57 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> fmap$(def (((x, w), new)) => (x, new, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #57 (line in Coconut source)
                            raise _coconut_FunctionMatchError('|> fmap$(def (((x, w), new)) => (x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                        return (x, new, w)  #57 (line in Coconut source)

                return _coconut_lambda_2  #57 (line in Coconut source)
            def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    part = r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    try: part = _coconut_lambda_locals_1['part'] if 'part' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #57 (line in Coconut source)
                    except _coconut.NameError: pass  #57 (line in Coconut source)
                    try: r = _coconut_lambda_locals_1['r'] if 'r' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #57 (line in Coconut source)
                    except _coconut.NameError: pass  #57 (line in Coconut source)
                    try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[2]()  #57 (line in Coconut source)
                    except _coconut.NameError: pass  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                        _coconut_match_check_3 = False  #57 (line in Coconut source)
                        if TYPE_CHECKING:  #57 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_sentinel  #57 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_sentinel  #57 (line in Coconut source)
                            x = _coconut_sentinel  #57 (line in Coconut source)
                            new = _coconut_sentinel  #57 (line in Coconut source)
                            w = _coconut_sentinel  #57 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_args[0]  #57 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3):  #57 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_5[0]  #57 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_match_temp_5[1]  #57 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_5[2]  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_3 = True  #57 (line in Coconut source)
                        if _coconut_match_check_3:  #57 (line in Coconut source)
                            x = _coconut_match_set_name_x  #57 (line in Coconut source)
                            new = _coconut_match_set_name_new  #57 (line in Coconut source)
                            w = _coconut_match_set_name_w  #57 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #57 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_focus(l, part => runRWST(m, r, part) |> fmap$(def ((x, new, w)) => ((x, w), new)), s)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #57 (line in Coconut source)
                            raise _coconut_FunctionMatchError('_focus(l, part => runRWST(m, r, part) |> fmap$(def ((x, new, w)) => ((x, w), new)), s)', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                        return ((x, w), new)  #57 (line in Coconut source)

                return _coconut_lambda_3  #57 (line in Coconut source)
            return RWST(lambda r, s:  #53 (line in Coconut source)
                ((fmap)(((lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, )))), _focus(l, lambda part:  #54 (line in Coconut source)
                (fmap)(((lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #55 (line in Coconut source)
                (lambda: (lambda: part, lambda: r, lambda: s, )))), runRWST(_coconut_case_m_4, r, part)), s))))  #54 (line in Coconut source)
        _coconut_case_m_5 = _coconut_sentinel  #57 (line in Coconut source)
        if (defines)(_coconut_case_m_5, "__hoist__"):  #57 (line in Coconut source)
            return hoist(_coconut_partial(zoom, l), _coconut_case_m_5)  #57 (line in Coconut source)
        _coconut_case_m_6 = _coconut_sentinel  #58 (line in Coconut source)
        return noInstance("Zoom", _coconut_case_m_6)  #58 (line in Coconut source)


else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('0 l, m', {"l": 'Traversal', "m": 'T.Any', "return": 'T.Any'})  #46 (line in Coconut source)
    def zoom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """
    zoom :: Zoom m n s t => Lens' t s -> m c -> n c
    -- runs an action whose state is one part of a larger state, in the
    --  larger state; through a traversal, it's run on every focus, in
    --  order, and the results are mappended
    """  #40 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_4:  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("l" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_args[0]  #48 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, StateOp):  #48 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, StateOp, 'StateOp', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_4 = True  #48 (line in Coconut source)
            if _coconut_match_check_4:  #48 (line in Coconut source)
                l = _coconut_match_set_name_l  #48 (line in Coconut source)
                func = _coconut_match_set_name_func  #48 (line in Coconut source)

                return _coconut_tail_call_of(StateOp)(lambda s: runIdentity(_focus(l, _coconut_base_compose(func, (Identity, 0, False)), s)))  #48 (line in Coconut source)

        if not _coconut_match_check_4:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #49 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #49 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_8  #49 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Polymorphic):  #49 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_4 = True  #49 (line in Coconut source)
            if _coconut_match_check_4:  #49 (line in Coconut source)
                l = _coconut_match_set_name_l  #49 (line in Coconut source)
                m = _coconut_match_set_name_m  #49 (line in Coconut source)

                return _coconut_tail_call_of(ByType)("zoom", lambda example: zoom(l, (asTypeOf)(m, example)))  #49 (line in Coconut source)

        if not _coconut_match_check_4:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #50 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #50 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_10  #50 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_4 = True  #50 (line in Coconut source)
            if _coconut_match_check_4:  #50 (line in Coconut source)
                l = _coconut_match_set_name_l  #50 (line in Coconut source)
                m = _coconut_match_set_name_m  #50 (line in Coconut source)
                if (defines)(m, "__zoom__"):  #50 (line in Coconut source)

                    return _coconut_tail_call_of(method(m, "__zoom__"))(l)  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_4 = False  #50 (line in Coconut source)

        if not _coconut_match_check_4:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #51 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #51 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_12  #51 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, State):  #51 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_13  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_4 = True  #51 (line in Coconut source)
            if _coconut_match_check_4:  #51 (line in Coconut source)
                l = _coconut_match_set_name_l  #51 (line in Coconut source)
                m = _coconut_match_set_name_m  #51 (line in Coconut source)

                return _coconut_tail_call_of(State)(lambda s: runIdentity(_focus(l, _coconut_base_compose(_coconut_partial(runState, m), (Identity, 0, False)), s)))  #51 (line in Coconut source)

        if not _coconut_match_check_4:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #52 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #52 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_14  #52 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, StateT):  #52 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_4 = True  #52 (line in Coconut source)
            if _coconut_match_check_4:  #52 (line in Coconut source)
                l = _coconut_match_set_name_l  #52 (line in Coconut source)
                m = _coconut_match_set_name_m  #52 (line in Coconut source)

                return _coconut_tail_call_of(StateT)(lambda s: _focus(l, _coconut_partial(runStateT, m), s))  #52 (line in Coconut source)

        if not _coconut_match_check_4:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #53 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #53 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_16  #53 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, RWST):  #53 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_17  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_4 = True  #53 (line in Coconut source)
            if _coconut_match_check_4:  #53 (line in Coconut source)
                l = _coconut_match_set_name_l  #53 (line in Coconut source)
                m = _coconut_match_set_name_m  #53 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        try: r = _coconut_lambda_locals_0['r'] if 'r' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #57 (line in Coconut source)
                        except _coconut.NameError: pass  #57 (line in Coconut source)
                        try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #57 (line in Coconut source)
                        except _coconut.NameError: pass  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                            _coconut_match_check_2 = False  #57 (line in Coconut source)
                            if TYPE_CHECKING:  #57 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_sentinel  #57 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_sentinel  #57 (line in Coconut source)
                                x = _coconut_sentinel  #57 (line in Coconut source)
                                w = _coconut_sentinel  #57 (line in Coconut source)
                                new = _coconut_sentinel  #57 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_args[0]  #57 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #57 (line in Coconut source)
                                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                                    _coconut_match_set_name_new = _coconut_match_temp_3[1]  #57 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #57 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #57 (line in Coconut source)
                                        _coconut_match_set_name_w = _coconut_match_temp_4[1]  #57 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                            _coconut_match_check_2 = True  #57 (line in Coconut source)
                            if _coconut_match_check_2:  #57 (line in Coconut source)
                                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                                w = _coconut_match_set_name_w  #57 (line in Coconut source)
                                new = _coconut_match_set_name_new  #57 (line in Coconut source)
                            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #57 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> fmap$(def (((x, w), new)) => (x, new, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                            if _coconut_match_check_2 is False:  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('|> fmap$(def (((x, w), new)) => (x, new, w))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            return (x, new, w)  #57 (line in Coconut source)

                    return _coconut_lambda_2  #57 (line in Coconut source)
                def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        part = r = s = _coconut.typing.cast(_coconut.typing.Any, None)  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        try: part = _coconut_lambda_locals_1['part'] if 'part' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #57 (line in Coconut source)
                        except _coconut.NameError: pass  #57 (line in Coconut source)
                        try: r = _coconut_lambda_locals_1['r'] if 'r' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #57 (line in Coconut source)
                        except _coconut.NameError: pass  #57 (line in Coconut source)
                        try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[2]()  #57 (line in Coconut source)
                        except _coconut.NameError: pass  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                            _coconut_match_check_3 = False  #57 (line in Coconut source)
                            if TYPE_CHECKING:  #57 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_sentinel  #57 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_sentinel  #57 (line in Coconut source)
                                x = _coconut_sentinel  #57 (line in Coconut source)
                                new = _coconut_sentinel  #57 (line in Coconut source)
                                w = _coconut_sentinel  #57 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_args[0]  #57 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3):  #57 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #57 (line in Coconut source)
                                    _coconut_match_set_name_new = _coconut_match_temp_5[1]  #57 (line in Coconut source)
                                    _coconut_match_set_name_w = _coconut_match_temp_5[2]  #57 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                        _coconut_match_check_3 = True  #57 (line in Coconut source)
                            if _coconut_match_check_3:  #57 (line in Coconut source)
                                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                                new = _coconut_match_set_name_new  #57 (line in Coconut source)
                                w = _coconut_match_set_name_w  #57 (line in Coconut source)
                            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #57 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_focus(l, part => runRWST(m, r, part) |> fmap$(def ((x, new, w)) => ((x, w), new)), s)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                            if _coconut_match_check_3 is False:  #57 (line in Coconut source)
                                raise _coconut_FunctionMatchError('_focus(l, part => runRWST(m, r, part) |> fmap$(def ((x, new, w)) => ((x, w), new)), s)', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                            return ((x, w), new)  #57 (line in Coconut source)

                    return _coconut_lambda_3  #57 (line in Coconut source)
                return _coconut_tail_call_of(RWST)(lambda r, s:  #53 (line in Coconut source)
                    ((fmap)(((lambda _coconut_lambda_arg_0: ([((x, new, w)) for [_coconut_lambda_arg_0_0, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, w] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: r, lambda: s, )))), _focus(l, lambda part:  #54 (line in Coconut source)
                    (fmap)(((lambda _coconut_lambda_arg_0: ([(((x, w), new)) for [x, new, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #55 (line in Coconut source)
                    (lambda: (lambda: part, lambda: r, lambda: s, )))), runRWST(m, r, part)), s))))  #54 (line in Coconut source)

        if not _coconut_match_check_4:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("l" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("l")  #57 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #57 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_match_temp_18  #57 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_19  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_4 = True  #57 (line in Coconut source)
            if _coconut_match_check_4:  #57 (line in Coconut source)
                l = _coconut_match_set_name_l  #57 (line in Coconut source)
                m = _coconut_match_set_name_m  #57 (line in Coconut source)
                if (defines)(m, "__hoist__"):  #57 (line in Coconut source)

                    return _coconut_tail_call_of(hoist)(_coconut_partial(zoom, l), m)  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_4 = False  #57 (line in Coconut source)

        if not _coconut_match_check_4:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #58 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_20  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_4 = True  #58 (line in Coconut source)
            if _coconut_match_check_4:  #58 (line in Coconut source)
                m = _coconut_match_set_name_m  #58 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Zoom", m)  #58 (line in Coconut source)



        if _coconut_match_check_4 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def zoom:', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




@_coconut_tco  #61 (line in Coconut source)
def magnify(l: Getter, m: T.Any) -> T.Any:  #61 (line in Coconut source)
    """
    magnify :: Magnify m n b a => Getter a b -> m c -> n c
    -- runs an action whose environment is one part of a larger one, in the
    --  larger one
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(view, l), m)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(magnify)  #61 (line in Coconut source)


__all__ = ["zoom", "magnify"]  #70 (line in Coconut source)
