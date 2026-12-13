#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x32e43ed8

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Bifoldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bifoldable: folds over both arguments of a Bifunctor (Either,
pairs, Const, or any type with a __bitoList__ method returning an
iterable of Left and Right items).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import mempty  #10 (line in Coconut source)


@_coconut_tco  #13 (line in Coconut source)
def _bitoList(x: T.Any) -> T.List[T.Any]:  #13 (line in Coconut source)
    """The contents of x, as Left(a)s and Right(b)s."""  #14 (line in Coconut source)
    if (hasattr)(x, "__bitoList__"):  #15 (line in Coconut source)
        return _coconut_tail_call(list, x.__bitoList__())  #16 (line in Coconut source)
    _coconut_case_match_to_0 = x  #17 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        a = _coconut_sentinel  #18 (line in Coconut source)
    _coconut_match_temp_1 = Left  #18 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #18 (line in Coconut source)
    _coconut_case_match_check_0 = True  #18 (line in Coconut source)
    if _coconut_case_match_check_0:  #18 (line in Coconut source)
        _coconut_case_match_check_0 = False  #18 (line in Coconut source)
        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #18 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #18 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, Left)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #18 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_case_match_to_0[0]  #18 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #18 (line in Coconut source)
                if _coconut_match_temp_2:  #18 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_case_match_check_0:  #18 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #18 (line in Coconut source)
                    a = _coconut_match_set_name_a  #18 (line in Coconut source)

        if not _coconut_case_match_check_0:  #18 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_case_match_to_0, Left)):  #18 (line in Coconut source)
                _coconut_case_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_case_match_check_0:  #18 (line in Coconut source)
                _coconut_case_match_check_0 = False  #18 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #18 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #18 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #18 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_case_match_to_0  #18 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #18 (line in Coconut source)
                    if _coconut_case_match_check_0:  #18 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #18 (line in Coconut source)
                            a = _coconut_match_set_name_a  #18 (line in Coconut source)

                if not _coconut_case_match_check_0:  #18 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #18 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #18 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #18 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #18 (line in Coconut source)
                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #18 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 1:  #18 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #18 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #18 (line in Coconut source)
                        if _coconut_match_temp_4 is not _coconut_sentinel:  #18 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_4  #18 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #18 (line in Coconut source)
                    if _coconut_case_match_check_0:  #18 (line in Coconut source)
                        if _coconut_match_set_name_a is not _coconut_sentinel:  #18 (line in Coconut source)
                            a = _coconut_match_set_name_a  #18 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #18 (line in Coconut source)
        return [Left(a),]  #19 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #20 (line in Coconut source)
        if TYPE_CHECKING:  #20 (line in Coconut source)
            b = _coconut_sentinel  #20 (line in Coconut source)
        _coconut_match_temp_6 = Right  #20 (line in Coconut source)
        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_6, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_6)  #20 (line in Coconut source)
        _coconut_case_match_check_0 = True  #20 (line in Coconut source)
        if _coconut_case_match_check_0:  #20 (line in Coconut source)
            _coconut_case_match_check_0 = False  #20 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                if (_coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, Right)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #20 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_case_match_to_0[0]  #20 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #20 (line in Coconut source)
                    if _coconut_match_temp_7:  #20 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #20 (line in Coconut source)
                if _coconut_case_match_check_0:  #20 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #20 (line in Coconut source)
                        b = _coconut_match_set_name_b  #20 (line in Coconut source)

            if not _coconut_case_match_check_0:  #20 (line in Coconut source)
                if (not _coconut_match_temp_5) and (_coconut.isinstance(_coconut_case_match_to_0, Right)):  #20 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #20 (line in Coconut source)
                if _coconut_case_match_check_0:  #20 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #20 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #20 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #20 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_0  #20 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_case_match_check_0:  #20 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #20 (line in Coconut source)
                                b = _coconut_match_set_name_b  #20 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #20 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #20 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #20 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #20 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #20 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #20 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_8) < 1:  #20 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #20 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_8[0], _coconut_sentinel)  #20 (line in Coconut source)
                            if _coconut_match_temp_9 is not _coconut_sentinel:  #20 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_9  #20 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #20 (line in Coconut source)
                        if _coconut_case_match_check_0:  #20 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #20 (line in Coconut source)
                                b = _coconut_match_set_name_b  #20 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #20 (line in Coconut source)
            return [Right(b),]  #21 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #22 (line in Coconut source)
        _coconut_match_temp_10 = False  #22 (line in Coconut source)
        _coconut_match_set_name_p = _coconut_sentinel  #22 (line in Coconut source)
        _coconut_match_set_name_q = _coconut_sentinel  #22 (line in Coconut source)
        if TYPE_CHECKING:  #22 (line in Coconut source)
            p = _coconut_sentinel  #22 (line in Coconut source)
            q = _coconut_sentinel  #22 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable):  #22 (line in Coconut source)
            _coconut_match_temp_10 = not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)  #22 (line in Coconut source)
            _coconut_match_temp_11 = _coconut.list(_coconut_case_match_to_0)  #22 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_11) >= 2:  #22 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11[-2]  #22 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_11[-1]  #22 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_temp_11[:-2]  #22 (line in Coconut source)
                _coconut_case_match_check_0 = True  #22 (line in Coconut source)
        if _coconut_case_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_set_name_p is not _coconut_sentinel:  #22 (line in Coconut source)
                p = _coconut_match_set_name_p  #22 (line in Coconut source)
            if _coconut_match_set_name_q is not _coconut_sentinel:  #22 (line in Coconut source)
                q = _coconut_match_set_name_q  #22 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(x, tuple)):  #22 (line in Coconut source)
            _coconut_case_match_check_0 = False  #22 (line in Coconut source)
        if _coconut_case_match_check_0 and (_coconut_match_temp_10):  #22 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (*_, p, q) if x `isinstance` tuple:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #22 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #22 (line in Coconut source)
            return [Left(p), Right(q)]  #23 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #24 (line in Coconut source)
        _coconut_case_match_check_0 = True  #24 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #24 (line in Coconut source)
            pass  #25 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #17 (line in Coconut source)
        if TYPE_CHECKING:  #17 (line in Coconut source)
            _coconut.match_already_handled()  #17 (line in Coconut source)

    from prelude.Data.Functor.Const import Const  #26 (line in Coconut source)
    if (isinstance)(x, Const):  #27 (line in Coconut source)
        return [Left(x.getConst),]  #28 (line in Coconut source)
    raise TypeError("{_coconut_format_0} is not Bifoldable".format(_coconut_format_0=(type(x).__name__)))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bitoList)  #31 (line in Coconut source)

def _either(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], e: T.Any) -> T.Any:  #32 (line in Coconut source)
    return f(e.x) if (isinstance)(e, Left) else g(e.x)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #35 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def bifoldMap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #36 (line in Coconut source)
    """
    bifoldMap :: Monoid m => (a -> m) -> (b -> m) -> p a b -> m
    """  #39 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: mappend, 2: mempty}, 3, ())), (map)(_coconut_partial(_either, f, g), _bitoList(x)))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldMap)  #46 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def bifoldr(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #47 (line in Coconut source)
    """
    bifoldr :: (a -> c -> c) -> (b -> c -> c) -> c -> p a b -> c
    """  #50 (line in Coconut source)
    return _coconut_tail_call(reduce, lambda acc, e: (f if (isinstance)(e, Left) else g)(e.x, acc), reversed(_bitoList(x)), init)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldr)  #53 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def bifoldl(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #54 (line in Coconut source)
    """
    bifoldl :: (c -> a -> c) -> (c -> b -> c) -> c -> p a b -> c
    """  #57 (line in Coconut source)
    return _coconut_tail_call(reduce, lambda acc, e: (f if (isinstance)(e, Left) else g)(acc, e.x), _bitoList(x), init)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldl)  #60 (line in Coconut source)

def biList(x: T.Any) -> T.List[T.Any]:  #61 (line in Coconut source)
    """
    biList :: Bifoldable t => t a a -> [a]
    """  #64 (line in Coconut source)
    return [e.x for e in _bitoList(x)]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biList)  #67 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def bilength(x: T.Any) -> int:  #68 (line in Coconut source)
    """
    bilength :: Bifoldable t => t a b -> Int
    """  #71 (line in Coconut source)
    return _coconut_tail_call(len, _bitoList(x))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bilength)  #74 (line in Coconut source)

def binull(x: T.Any) -> bool:  #75 (line in Coconut source)
    """
    binull :: Bifoldable t => t a b -> Bool
    """  #78 (line in Coconut source)
    return not _bitoList(x)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binull)  #81 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def biany(f: _coconut.typing.Callable[[T.Any], bool], g: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #82 (line in Coconut source)
    """
    biany :: Bifoldable t => (a -> Bool) -> (b -> Bool) -> t a b -> Bool
    """  #85 (line in Coconut source)
    return _coconut_tail_call(any, (_either(f, g, e) for e in _bitoList(x)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biany)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def biall(f: _coconut.typing.Callable[[T.Any], bool], g: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #89 (line in Coconut source)
    """
    biall :: Bifoldable t => (a -> Bool) -> (b -> Bool) -> t a b -> Bool
    """  #92 (line in Coconut source)
    return _coconut_tail_call(all, (_either(f, g, e) for e in _bitoList(x)))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biall)  #95 (line in Coconut source)

def bielem(y: T.Any, x: T.Any) -> bool:  #96 (line in Coconut source)
    """
    bielem :: (Bifoldable t, Eq a) => a -> t a a -> Bool
    """  #99 (line in Coconut source)
    return y in biList(x)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bielem)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def bisum(x: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    bisum :: (Bifoldable t, Num a) => t a a -> a
    """  #106 (line in Coconut source)
    return _coconut_tail_call(sum, biList(x))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisum)  #109 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def biproduct(x: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    biproduct :: (Bifoldable t, Num a) => t a a -> a
    """  #113 (line in Coconut source)
    return _coconut_tail_call(reduce, (_coconut.operator.mul), biList(x), 1)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biproduct)  #116 (line in Coconut source)

__all__ = ["bifoldMap", "bifoldr", "bifoldl", "biList", "bilength", "binull", "biany", "biall", "bielem", "bisum", "biproduct"]  #117 (line in Coconut source)
