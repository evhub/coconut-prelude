#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4568d98f

# Compiled with Coconut version 3.4.0-post_dev27
# This file was compiled from ../../../prelude-source/Control/Selective/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Selective (the selective package): between Applicative and Monad.

A selective functor can skip an effect depending on the result of another,
like a Monad, but the effects that it could have are known in advance, like
an Applicative's:

    whenS(asksYesNo("Delete it?"), delete)
    getOver(ifS(Over(["ask"]), Over(["yes"]), Over(["no"]))) == ["ask", "yes", "no"]
    getUnder(ifS(Under(["ask"]), Under(["yes"]), Under(["no"]))) == ["ask"]

Every Monad is one, as is every Applicative (which never skips anything);
define __select__ for a type to do something else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev27', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import liftA2  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import Polymorphic  #18 (line in Coconut source)
from prelude.base.enum import enumFromTo  #19 (line in Coconut source)
from prelude.base.enum import minBound  #19 (line in Coconut source)
from prelude.base.enum import maxBound  #19 (line in Coconut source)
from prelude.base.foldable import foldr  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.newtype import Wrapper  #22 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #24 (line in Coconut source)


# Instances:


class Selective(T.Protocol):  #30 (line in Coconut source)
    """
    class Applicative f => Selective f where
        select :: f (Either a b) -> f (a -> b) -> f b
    """  #34 (line in Coconut source)
    def __select__(self, other: T.Any, /) -> T.Any:  #35 (line in Coconut source)
        ...  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def select(x: T.Any, y: T.Any) -> T.Any:  #38 (line in Coconut source)
        """
    select :: Selective f => f (Either a b) -> f (a -> b) -> f b
    -- calls the function on what's in a Left, and skips it (and its effects,
    --  if possible) for a Right
    """  #38 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #43 (line in Coconut source)
    def select(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    select :: Selective f => f (Either a b) -> f (a -> b) -> f b
    -- calls the function on what's in a Left, and skips it (and its effects,
    --  if possible) for a Right
    """  #38 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #38 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #38 (line in Coconut source)
        while True:  #38 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #45 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #45 (line in Coconut source)
                    x = _coconut_sentinel  #45 (line in Coconut source)
                    y = _coconut_sentinel  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #45 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Polymorphic):  #45 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #45 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)
                    y = _coconut_match_set_name_y  #45 (line in Coconut source)
                    if not ((isinstance)(y, Polymorphic)):  #45 (line in Coconut source)

                        try:  #45 (line in Coconut source)
                            _coconut_tre_check_0 = select is _coconut_recursive_func_0  #45 (line in Coconut source)
                        except _coconut.NameError:  #45 (line in Coconut source)
                            _coconut_tre_check_0 = False  #45 (line in Coconut source)
                        if _coconut_tre_check_0:  #45 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0((asTypeOf)(x, y), y)  #45 (line in Coconut source)
                            continue  #45 (line in Coconut source)
                        else:  #45 (line in Coconut source)
                            return _coconut_tail_call_of(select)((asTypeOf)(x, y), y)  #45 (line in Coconut source)

                    else:  #45 (line in Coconut source)
                        _coconut_match_check_0 = False  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #46 (line in Coconut source)
                    x = _coconut_sentinel  #46 (line in Coconut source)
                    y = _coconut_sentinel  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #46 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #46 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)
                    y = _coconut_match_set_name_y  #46 (line in Coconut source)
                    if (defines)(x, "__select__"):  #46 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__select__"))((asTypeOf)(y, x))  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut_match_check_0 = False  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #47 (line in Coconut source)
                    x = _coconut_sentinel  #47 (line in Coconut source)
                    y = _coconut_sentinel  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #47 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #47 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_5  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    x = _coconut_match_set_name_x  #47 (line in Coconut source)
                    y = _coconut_match_set_name_y  #47 (line in Coconut source)
                    if (defines)(x, "__ap__") and not ((defines)(x, "__bind__") or (defines)(x, "__join__")):  #47 (line in Coconut source)

                        return _coconut_tail_call_of(selectA)(x, y)  #47 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        _coconut_match_check_0 = False  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #48 (line in Coconut source)
                    x = _coconut_sentinel  #48 (line in Coconut source)
                    y = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #48 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    x = _coconut_match_set_name_x  #48 (line in Coconut source)
                    y = _coconut_match_set_name_y  #48 (line in Coconut source)

                    return _coconut_tail_call_of(selectM)(x, y)  #48 (line in Coconut source)



            if _coconut_match_check_0 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def select:', _coconut_match_args)  #38 (line in Coconut source)
            return None  #38 (line in Coconut source)

    _coconut_recursive_func_0 = select  #38 (line in Coconut source)



@_coconut_tco  #51 (line in Coconut source)
def selectA(x: T.Any, y: T.Any) -> T.Any:  #51 (line in Coconut source)
    """
    selectA :: Applicative f => f (Either a b) -> f (a -> b) -> f b
    -- a select for any Applicative, which always has the effects of both
    """  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def _coconut_lambda_0(e: T.Any, f: T.Any):  #56 (line in Coconut source)
        return _coconut_tail_call_of(either)(f, ident, e)  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #56 (line in Coconut source)



    return _coconut_tail_call_of(liftA2)((_coconut_lambda_0), x, y)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectA)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def selectM(x: T.Any, y: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    selectM :: Monad f => f (Either a b) -> f (a -> b) -> f b
    -- a select for any Monad, which skips y for a Right
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of((bind))(x, _coconut_lambda_partial(either, lambda z: (fmap)(lambda f: f(z), y), pure))  #64 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectM)  #59 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _coconut_op_U3c_U2a_U3f(x: T.Any, y: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    (<*?) = select
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(select)(x, y)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2a_U3f)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def apS(f: T.Any, x: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    apS :: Selective f => f (a -> b) -> f a -> f b
    -- <*>, from select
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(select)((fmap)(Left, f), (fmap)(lambda y: lambda g: g(y), x))  #84 (line in Coconut source)


# Conditions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apS)  #79 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def branch(x: T.Any, left: T.Any, right: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    branch :: Selective f => f (Either a b) -> f (a -> c) -> f (b -> c) -> f c
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(select)(select((fmap)(_coconut_partial(either, Left, _coconut_base_compose(Left, (Right, 0, False))), x), (fmap)(lambda f: _coconut_base_compose(f, (Right, 0, False)), left)), right)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(branch)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def ifS(cond: T.Any, m1: T.Any, m2: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    ifS :: Selective f => f Bool -> f a -> f a -> f a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(branch)((fmap)(lambda c: Left(()) if c else Right(()), cond), (fmap)(const, m1), (fmap)(const, m2))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifS)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def whenS(cond: T.Any, m: T.Any) -> T.Any:  #104 (line in Coconut source)
    """
    whenS :: Selective f => f Bool -> f () -> f ()
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(select)((fmap)(lambda c: Left(()) if c else Right(()), cond), (fmap)(const, m))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenS)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def fromMaybeS(default: T.Any, m: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    fromMaybeS :: Selective f => f a -> f (Maybe a) -> f a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(select)((fmap)(_coconut_partial(maybe, Left(()), Right), m), (fmap)(const, default))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMaybeS)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _coconut_op_U3c_U7c_U7c_U3e(m1: T.Any, m2: T.Any) -> T.Any:  #118 (line in Coconut source)
    """
    (<||>) :: Selective f => f Bool -> f Bool -> f Bool
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(ifS)(m1, pure(True), m2)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U7c_U7c_U3e)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _coconut_op_U3c_U26_U26_U3e(m1: T.Any, m2: T.Any) -> T.Any:  #125 (line in Coconut source)
    """
    (<&&>) :: Selective f => f Bool -> f Bool -> f Bool
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(ifS)(m1, m2, pure(False))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U26_U26_U3e)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def anyS(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #132 (line in Coconut source)
    """
    anyS :: Selective f => (a -> f Bool) -> [a] -> f Bool
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (_coconut_op_U3c_U7c_U7c_U3e)(pred(x), acc), pure(False), xs)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyS)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def allS(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #139 (line in Coconut source)
    """
    allS :: Selective f => (a -> f Bool) -> [a] -> f Bool
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (_coconut_op_U3c_U26_U26_U3e)(pred(x), acc), pure(True), xs)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allS)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _swap(m: T.Any) -> T.Any:  #146 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(either, Right, Left), m)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def orElse(m1: T.Any, m2: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    orElse :: (Selective f, Semigroup e) => f (Either e a) -> f (Either e a) -> f (Either e a)
    -- the first Right, or the errors of both
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(branch)(m1, (fmap)(lambda e2: lambda e1: either(lambda x: Left((mappend)(e1, x)), Right, e2), m2), pure(Right))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def andAlso(m1: T.Any, m2: T.Any) -> T.Any:  #157 (line in Coconut source)
    """
    andAlso :: (Selective f, Semigroup a) => f (Either e a) -> f (Either e a) -> f (Either e a)
    -- the results of both, or the first Left
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_swap)(orElse(_swap(m1), _swap(m2)))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andAlso)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def foldS(ms: _coconut.typing.Iterable[T.Any]) -> T.Any:  #165 (line in Coconut source)
    """
    foldS :: (Selective f, Foldable t, Monoid a) => t (f (Either e a)) -> f (Either e a)
    -- combines the results, stopping at the first Left
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(andAlso, pure(Right(mempty)), ms)  #170 (line in Coconut source)


# Loops:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldS)  #165 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def whileS(m: T.Any) -> T.Any:  #176 (line in Coconut source)
    """
    whileS :: Selective f => f Bool -> f ()
    -- runs m until it gives False (here, f has to be a Monad: an infinite
    --  tree of effects would need laziness)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda _: (fmap)(lambda again: Left(()) if again else Right(()), m), ())  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whileS)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def untilRight(m: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    untilRight :: (Monoid a, Selective f) => f (Either a b) -> f (a, b)
    -- runs m until it gives a Right, combining the Lefts (f has to be a Monad)
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_lambda_partial(either, lambda x: Left((mappend)(acc, x)), lambda y: Right((acc, y))), m), mempty)  #190 (line in Coconut source)


# Choosing by value:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilRight)  #185 (line in Coconut source)


def casesEnum(tp: T.Any) -> T.List[T.Any]:  #196 (line in Coconut source)
    """
    casesEnum :: (Bounded a, Enum a) => Cases a
    -- all the values of a type, which Haskell infers
    """  #200 (line in Coconut source)
    return list(enumFromTo(minBound(tp), maxBound(tp)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(casesEnum)  #196 (line in Coconut source)


def matchS(cases: _coconut.typing.Iterable[T.Any], m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #204 (line in Coconut source)
    """
    matchS :: (Eq a, Selective f) => Cases a -> f a -> (a -> f b) -> f (Either a b)
    -- func on the result of m, if it's one of the cases, which makes it
    --  possible to know the effects of func; Left of it if it isn't
    """  #209 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _coconut_where_try_case_0(tried, val):  #210 (line in Coconut source)
        return _coconut_tail_call_of(select)(  #211 (line in Coconut source)
            (fmap)(lambda e: Left(()) if e == Left(val) else Right(e), tried),  #212 (line in Coconut source)
            (fmap)(_coconut_base_compose(Right, (const, 0, False)), func(val)))  #213 (line in Coconut source)



    return reduce(_coconut_where_try_case_0, cases, (fmap)(Left, m))  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchS)  #204 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def matchM(cases: _coconut.typing.Iterable[T.Any], m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #217 (line in Coconut source)
    """
    matchM :: Monad m => Cases a -> m a -> (a -> m b) -> m (Either a b)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: (fmap)(Right, func(x)) if x in cases else pure(Left(x))))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchM)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def bindS(tp: T.Any, m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #224 (line in Coconut source)
    """
    bindS :: (Bounded a, Enum a, Eq a, Selective f) => f a -> (a -> f b) -> f b
    -- bind for a type with finitely many values, given first
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), matchS(casesEnum(tp), m, func))  #229 (line in Coconut source)


# Static analysis:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindS)  #224 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #235 (line in Coconut source)
if TYPE_CHECKING:  #235 (line in Coconut source)
    class _coconut_data_fields_Over(_coconut.typing.Tuple['_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #235 (line in Coconut source)
        __match_args__ = ('getOver',)  #235 (line in Coconut source)
        def __new__(cls, getOver: '_coconut_typevar_M_0'):  #235 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #235 (line in Coconut source)
        @_coconut.property  #235 (line in Coconut source)
        def getOver(self) -> '_coconut_typevar_M_0':  #235 (line in Coconut source)
            raise _coconut.NotImplementedError()  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    class _coconut_data_fields_Over(_coconut.typing.NamedTuple("Over", [("getOver", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #235 (line in Coconut source)
        __slots__ = ()  #235 (line in Coconut source)
class Over(_coconut_data_fields_Over[_coconut_typevar_M_0], Wrapper, _coconut.typing.Generic[_coconut_typevar_M_0]):  #235 (line in Coconut source)
    """
    newtype Over m a = Over {getOver :: m}
    -- only the effects (a Monoid) of a computation: all that it could have
    """  #239 (line in Coconut source)

    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('getOver',)  #235 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        getOver: _coconut_typevar_M_0  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOver,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Over[_coconut_typevar_M_0]:  #241 (line in Coconut source)
        return self  #241 (line in Coconut source)


    @classmethod  #243 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> Over[T.Any]:  #244 (line in Coconut source)
        return Over(mempty)  #244 (line in Coconut source)


    def __ap__(self, other: Over[_coconut_typevar_M_0]) -> Over[_coconut_typevar_M_0]:  #246 (line in Coconut source)
        return Over((mappend)(self.getOver, other.getOver))  #246 (line in Coconut source)


    def __select__(self, other: Over[_coconut_typevar_M_0]) -> Over[_coconut_typevar_M_0]:  #248 (line in Coconut source)
        return Over((mappend)(self.getOver, other.getOver))  #248 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOver',))  #248 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #251 (line in Coconut source)
if TYPE_CHECKING:  #251 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.Tuple['_coconut_typevar_M_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1]):  #251 (line in Coconut source)
        __match_args__ = ('getUnder',)  #251 (line in Coconut source)
        def __new__(cls, getUnder: '_coconut_typevar_M_1'):  #251 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #251 (line in Coconut source)
        @_coconut.property  #251 (line in Coconut source)
        def getUnder(self) -> '_coconut_typevar_M_1':  #251 (line in Coconut source)
            raise _coconut.NotImplementedError()  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    class _coconut_data_fields_Under(_coconut.typing.NamedTuple("Under", [("getUnder", '_coconut_typevar_M_1')]), _coconut.typing.Generic[_coconut_typevar_M_1]):  #251 (line in Coconut source)
        __slots__ = ()  #251 (line in Coconut source)
class Under(_coconut_data_fields_Under[_coconut_typevar_M_1], Wrapper, _coconut.typing.Generic[_coconut_typevar_M_1]):  #251 (line in Coconut source)
    """
    newtype Under m a = Under {getUnder :: m}
    -- only the effects (a Monoid) that a computation is sure to have
    """  #255 (line in Coconut source)

    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('getUnder',)  #251 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        getUnder: _coconut_typevar_M_1  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getUnder,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Under[_coconut_typevar_M_1]:  #257 (line in Coconut source)
        return self  #257 (line in Coconut source)


    @classmethod  #259 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> Under[T.Any]:  #260 (line in Coconut source)
        return Under(mempty)  #260 (line in Coconut source)


    def __ap__(self, other: Under[_coconut_typevar_M_1]) -> Under[_coconut_typevar_M_1]:  #262 (line in Coconut source)
        return Under((mappend)(self.getUnder, other.getUnder))  #262 (line in Coconut source)


    def __select__(self, other: Under[_coconut_typevar_M_1]) -> Under[_coconut_typevar_M_1]:  #264 (line in Coconut source)
        return self  #264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getUnder',))  #264 (line in Coconut source)

getOver = ((lambda _coconut_obj: _coconut_obj.getOver) if TYPE_CHECKING else _coconut.operator.attrgetter("getOver"))  #267 (line in Coconut source)
getUnder = ((lambda _coconut_obj: _coconut_obj.getUnder) if TYPE_CHECKING else _coconut.operator.attrgetter("getUnder"))  #268 (line in Coconut source)


__all__ = [  #271 (line in Coconut source)
    "Selective",  #272 (line in Coconut source)
    "select",  #273 (line in Coconut source)
    "selectA",  #274 (line in Coconut source)
    "selectM",  #275 (line in Coconut source)
    "apS",  #276 (line in Coconut source)
    "branch",  #277 (line in Coconut source)
    "ifS",  #278 (line in Coconut source)
    "whenS",  #279 (line in Coconut source)
    "fromMaybeS",  #280 (line in Coconut source)
    "anyS",  #281 (line in Coconut source)
    "allS",  #282 (line in Coconut source)
    "orElse",  #283 (line in Coconut source)
    "andAlso",  #284 (line in Coconut source)
    "foldS",  #285 (line in Coconut source)
    "whileS",  #286 (line in Coconut source)
    "untilRight",  #287 (line in Coconut source)
    "casesEnum",  #288 (line in Coconut source)
    "matchS",  #289 (line in Coconut source)
    "matchM",  #290 (line in Coconut source)
    "bindS",  #291 (line in Coconut source)
    "Over",  #292 (line in Coconut source)
    "Under",  #293 (line in Coconut source)
    "getOver",  #294 (line in Coconut source)
    "getUnder", "_coconut_op_U3c_U2a_U3f", "_coconut_op_U3c_U7c_U7c_U3e", "_coconut_op_U3c_U26_U26_U3e"]  #295 (line in Coconut source)
