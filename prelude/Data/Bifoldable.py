#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5d892af

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Bifoldable.coco by the Coconut compiler; edit that file rather than this one.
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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

from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Ordering  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #11 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.foldable import foldr1  #13 (line in Coconut source)
from prelude.base.foldable import foldl1  #13 (line in Coconut source)
from prelude.base.foldable import foldrM  #13 (line in Coconut source)
from prelude.base.foldable import foldlM  #13 (line in Coconut source)
from prelude.base.foldable import traverse_  #13 (line in Coconut source)
from prelude.base.foldable import asum  #13 (line in Coconut source)
from prelude.base.foldable import maximum  #13 (line in Coconut source)
from prelude.base.foldable import minimum  #13 (line in Coconut source)
from prelude.base.foldable import maximumBy  #13 (line in Coconut source)
from prelude.base.foldable import minimumBy  #13 (line in Coconut source)
from prelude.base.foldable import concat  #13 (line in Coconut source)
from prelude.base.foldable import find  #13 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    def _bitoList(x: T.Any) -> T.List[T.Any]:  #29 (line in Coconut source)
        """The contents of x, as Left(a)s and Right(b)s."""  #29 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[T.Any]'})  #29 (line in Coconut source)
    def _bitoList(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)
        """The contents of x, as Left(a)s and Right(b)s."""  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #29 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #29 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
        if TYPE_CHECKING:  #29 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #29 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                x = _coconut_sentinel  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #32 (line in Coconut source)
                    x = _coconut_match_set_name_x  #32 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__bitoList__")):  #32 (line in Coconut source)
                _coconut_match_check_0 = False  #32 (line in Coconut source)

            if _coconut_match_check_0:  #32 (line in Coconut source)

                    if TYPE_CHECKING:  #32 (line in Coconut source)
                        assert (defines)(x, "__bitoList__")  #32 (line in Coconut source)
                    return list(method(x, "__bitoList__")())  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Left)):  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #33 (line in Coconut source)
                if TYPE_CHECKING:  #33 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #33 (line in Coconut source)
                    a = _coconut_sentinel  #33 (line in Coconut source)
                if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Left):  #33 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  #33 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #33 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #33 (line in Coconut source)
                        a = _coconut_match_set_name_a  #33 (line in Coconut source)

            if _coconut_match_check_0:  #33 (line in Coconut source)

                    return [Left(a),]  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Right)):  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #34 (line in Coconut source)
                if TYPE_CHECKING:  #34 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #34 (line in Coconut source)
                    b = _coconut_sentinel  #34 (line in Coconut source)
                if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Right):  #34 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  #34 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #34 (line in Coconut source)
                        b = _coconut_match_set_name_b  #34 (line in Coconut source)

            if _coconut_match_check_0:  #34 (line in Coconut source)

                    return [Right(b),]  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            _coconut_match_temp_5 = False  #35 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #35 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #35 (line in Coconut source)
            _coconut_match_set_name_q = _coconut_sentinel  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                x = _coconut_sentinel  #35 (line in Coconut source)
                p = _coconut_sentinel  #35 (line in Coconut source)
                q = _coconut_sentinel  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Iterable):  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #35 (line in Coconut source)
                    _coconut_match_temp_5 = not (_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #35 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.list(_coconut_match_temp_6)  #35 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_7) >= 2:  #35 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_7[-2]  #35 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_7[-1]  #35 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[:-2]  #35 (line in Coconut source)
                        if not _coconut_match_kwargs:  #35 (line in Coconut source)
                            _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #35 (line in Coconut source)
                    p = _coconut_match_set_name_p  #35 (line in Coconut source)
                if _coconut_match_set_name_q is not _coconut_sentinel:  #35 (line in Coconut source)
                    q = _coconut_match_set_name_q  #35 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_plain_tuple(x)):  #35 (line in Coconut source)
                _coconut_match_check_0 = False  #35 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_5):  #35 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _bitoList:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #35 (line in Coconut source)

            if _coconut_match_check_0:  #35 (line in Coconut source)

                    if TYPE_CHECKING:  #35 (line in Coconut source)
                        assert _is_plain_tuple(x)  #35 (line in Coconut source)
                    return [Left(p), Right(q)]  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                x = _coconut_sentinel  #36 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)

            if _coconut_match_check_0:  #36 (line in Coconut source)

                    raise TypeError("{_coconut_format_0} is not Bifoldable".format(_coconut_format_0=(type(x).__name__)))  #37 (line in Coconut source)



        if _coconut_match_check_0 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bitoList:', _coconut_match_args)  #29 (line in Coconut source)




@_coconut_tco  #40 (line in Coconut source)
def _either(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], e: T.Any) -> T.Any:  #40 (line in Coconut source)
    if (isinstance)(e, Left):  #41 (line in Coconut source)
        return _coconut_tail_call_of(f)(e.x)  #41 (line in Coconut source)
    return _coconut_tail_call_of(g)(e.x)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #40 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def bifoldMap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #44 (line in Coconut source)
    """
    bifoldMap :: Monoid m => (a -> m) -> (b -> m) -> p a b -> m
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: mappend, 2: mempty}, 3, ())))((map)(_coconut_partial(_either, f, g), _bitoList(x)))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldMap)  #44 (line in Coconut source)


def bifoldr(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #55 (line in Coconut source)
    """
    bifoldr :: (a -> c -> c) -> (b -> c -> c) -> c -> p a b -> c
    """  #58 (line in Coconut source)
    return reduce(lambda acc, e: (f if (isinstance)(e, Left) else g)(e.x, acc), reversed(_bitoList(x)), init)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldr)  #55 (line in Coconut source)


def bifoldl(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #62 (line in Coconut source)
    """
    bifoldl :: (c -> a -> c) -> (c -> b -> c) -> c -> p a b -> c
    """  #65 (line in Coconut source)
    return reduce(lambda acc, e: (f if (isinstance)(e, Left) else g)(acc, e.x), _bitoList(x), init)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldl)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def bifold(x: T.Any) -> T.Any:  #69 (line in Coconut source)
    """
    bifold :: (Bifoldable p, Monoid m) => p m m -> m
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(bifoldMap)(ident, ident, x)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifold)  #69 (line in Coconut source)


bifoldr_ = bifoldr  #76 (line in Coconut source)
bifoldl_ = bifoldl  #77 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def bifoldr1(f: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], _coconut_typevar_A_0], x: T.Any) -> _coconut_typevar_A_0:  #80 (line in Coconut source)
    """
    bifoldr1 :: Bifoldable t => (a -> a -> a) -> t a a -> a
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(foldr1)(f, biList(x))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldr1)  #80 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def bifoldl1(f: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], _coconut_typevar_A_1], x: T.Any) -> _coconut_typevar_A_1:  #87 (line in Coconut source)
    """
    bifoldl1 :: Bifoldable t => (a -> a -> a) -> t a a -> a
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(foldl1)(f, biList(x))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldl1)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def bifoldrM(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #94 (line in Coconut source)
    """
    bifoldrM :: (Bifoldable t, Monad m) => (a -> c -> m c) -> (b -> c -> m c) -> c -> t a b -> m c
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(foldrM)(lambda e, acc: (f if (isinstance)(e, Left) else g)(e.x, acc), init, _bitoList(x))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldrM)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def bifoldlM(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], init: T.Any, x: T.Any) -> T.Any:  #101 (line in Coconut source)
    """
    bifoldlM :: (Bifoldable t, Monad m) => (a -> b -> m a) -> (a -> c -> m a) -> a -> t b c -> m a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(lambda acc, e: (f if (isinstance)(e, Left) else g)(acc, e.x), init, _bitoList(x))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifoldlM)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def bitraverse_(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    bitraverse_ :: (Bifoldable t, Applicative f) => (a -> f c) -> (b -> f d) -> t a b -> f ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(_coconut_partial(_either, f, g), _bitoList(x))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraverse_)  #108 (line in Coconut source)


bimapM_ = bitraverse_  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def bifor_(x: T.Any, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #118 (line in Coconut source)
    """
    bifor_ :: (Bifoldable t, Applicative f) => t a b -> (a -> f c) -> (b -> f d) -> f ()
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse_)(f, g, x)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifor_)  #118 (line in Coconut source)


biforM_ = bifor_  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def bisequence_(x: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    bisequence_ :: (Bifoldable t, Applicative f) => t (f a) (f b) -> f ()
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse_)(ident, ident, x)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisequence_)  #128 (line in Coconut source)


bisequenceA_ = bisequence_  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def biasum(x: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    biasum :: (Bifoldable t, Alternative f) => t (f a) (f a) -> f a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(asum)(biList(x))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biasum)  #138 (line in Coconut source)


bimsum = biasum  #145 (line in Coconut source)


def biList(x: T.Any) -> T.List[T.Any]:  #148 (line in Coconut source)
    """
    biList :: Bifoldable t => t a a -> [a]
    """  #151 (line in Coconut source)
    return [e.x for e in _bitoList(x)]  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biList)  #148 (line in Coconut source)


def bilength(x: T.Any) -> int:  #155 (line in Coconut source)
    """
    bilength :: Bifoldable t => t a b -> Int
    """  #158 (line in Coconut source)
    return len(_bitoList(x))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bilength)  #155 (line in Coconut source)


def binull(x: T.Any) -> bool:  #162 (line in Coconut source)
    """
    binull :: Bifoldable t => t a b -> Bool
    """  #165 (line in Coconut source)
    return not _bitoList(x)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binull)  #162 (line in Coconut source)


def biany(f: _coconut.typing.Callable[[T.Any], bool], g: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #169 (line in Coconut source)
    """
    biany :: Bifoldable t => (a -> Bool) -> (b -> Bool) -> t a b -> Bool
    """  #172 (line in Coconut source)
    return any((_either(f, g, e) for e in _bitoList(x)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biany)  #169 (line in Coconut source)


def biall(f: _coconut.typing.Callable[[T.Any], bool], g: _coconut.typing.Callable[[T.Any], bool], x: T.Any) -> bool:  #176 (line in Coconut source)
    """
    biall :: Bifoldable t => (a -> Bool) -> (b -> Bool) -> t a b -> Bool
    """  #179 (line in Coconut source)
    return all((_either(f, g, e) for e in _bitoList(x)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biall)  #176 (line in Coconut source)


def bielem(y: T.Any, x: T.Any) -> bool:  #183 (line in Coconut source)
    """
    bielem :: (Bifoldable t, Eq a) => a -> t a a -> Bool
    """  #186 (line in Coconut source)
    return y in biList(x)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bielem)  #183 (line in Coconut source)


def bisum(x: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    bisum :: (Bifoldable t, Num a) => t a a -> a
    """  #193 (line in Coconut source)
    return sum(biList(x))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisum)  #190 (line in Coconut source)


def biproduct(x: T.Any) -> T.Any:  #197 (line in Coconut source)
    """
    biproduct :: (Bifoldable t, Num a) => t a a -> a
    """  #200 (line in Coconut source)
    return reduce((_coconut.operator.mul), biList(x), 1)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biproduct)  #197 (line in Coconut source)


def binotElem(y: T.Any, x: T.Any) -> bool:  #204 (line in Coconut source)
    """
    binotElem :: (Bifoldable t, Eq a) => a -> t a a -> Bool
    """  #207 (line in Coconut source)
    return not bielem(y, x)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binotElem)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def biconcat(x: T.Any) -> T.Any:  #211 (line in Coconut source)
    """
    biconcat :: Bifoldable t => t [a] [a] -> [a]
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(concat)(biList(x))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biconcat)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def biconcatMap(f: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], g: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], x: T.Any) -> T.Any:  #218 (line in Coconut source)
    """
    biconcatMap :: Bifoldable t => (a -> [c]) -> (b -> [c]) -> t a b -> [c]
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(concat)([_either(f, g, e) for e in _bitoList(x)])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biconcatMap)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def bimaximum(x: T.Any) -> T.Any:  #225 (line in Coconut source)
    """
    bimaximum :: (Bifoldable t, Ord a) => t a a -> a
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(maximum)(biList(x))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimaximum)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def biminimum(x: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    biminimum :: (Bifoldable t, Ord a) => t a a -> a
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(minimum)(biList(x))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biminimum)  #232 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def bimaximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Ordering], x: T.Any) -> _coconut_typevar_A_2:  #239 (line in Coconut source)
    """
    bimaximumBy :: Bifoldable t => (a -> a -> Ordering) -> t a a -> a
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(maximumBy)(cmp, biList(x))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimaximumBy)  #239 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def biminimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_A_3], Ordering], x: T.Any) -> _coconut_typevar_A_3:  #246 (line in Coconut source)
    """
    biminimumBy :: Bifoldable t => (a -> a -> Ordering) -> t a a -> a
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(minimumBy)(cmp, biList(x))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biminimumBy)  #246 (line in Coconut source)


def biand(x: T.Any) -> bool:  #253 (line in Coconut source)
    """
    biand :: Bifoldable t => t Bool Bool -> Bool
    """  #256 (line in Coconut source)
    return all(biList(x))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biand)  #253 (line in Coconut source)


def bior(x: T.Any) -> bool:  #260 (line in Coconut source)
    """
    bior :: Bifoldable t => t Bool Bool -> Bool
    """  #263 (line in Coconut source)
    return any(biList(x))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bior)  #260 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def bifind(pred: _coconut.typing.Callable[[_coconut_typevar_A_4], bool], x: T.Any) -> Maybe[_coconut_typevar_A_4]:  #267 (line in Coconut source)
    """
    bifind :: Bifoldable t => (a -> Bool) -> t a a -> Maybe a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(find)(pred, biList(x))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bifind)  #267 (line in Coconut source)


__all__ = ["bifoldMap", "bifoldr", "bifoldl", "biList", "bilength", "binull", "biany", "biall", "bielem", "bisum", "biproduct", "bifold", "bifoldr_", "bifoldl_", "bifoldr1", "bifoldl1", "bifoldrM", "bifoldlM", "bitraverse_", "bimapM_", "bifor_", "biforM_", "bisequence_", "bisequenceA_", "biasum", "bimsum", "binotElem", "biconcat", "biconcatMap", "bimaximum", "biminimum", "bimaximumBy", "biminimumBy", "biand", "bior", "bifind"]  #274 (line in Coconut source)
