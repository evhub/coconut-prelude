#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x293848d5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Profunctor/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What the types of Data.Profunctor's modules, and Data.Bifunctor's, have in
common.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Profunctor import closed  #8 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #8 (line in Coconut source)
from prelude.Data.Profunctor import first_  #8 (line in Coconut source)
from prelude.Data.Profunctor import left_  #8 (line in Coconut source)
from prelude.Data.Profunctor import map_  #8 (line in Coconut source)
from prelude.Data.Profunctor import right_  #8 (line in Coconut source)
from prelude.Data.Profunctor import second_  #8 (line in Coconut source)
from prelude.Data.Profunctor import unfirst  #8 (line in Coconut source)
from prelude.Data.Profunctor import unleft  #8 (line in Coconut source)
from prelude.Data.Profunctor import unright  #8 (line in Coconut source)
from prelude.Data.Profunctor import unsecond  #8 (line in Coconut source)
from prelude.Data.Profunctor import wander  #8 (line in Coconut source)


class Within():  #24 (line in Coconut source)
    """
    Base class for types that hold profunctors, and are whatever kind of
    profunctor those are. __within__(func) is itself with func (which takes
    any kind of p a b to a p s t) applied to what it holds.
    """  #29 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #32 (line in Coconut source)
        raise NotImplementedError  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __dimap__(  #35 (line in Coconut source)
        self,  #36 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #37 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #38 (line in Coconut source)
        ) -> T.Any:  #39 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(_coconut_partial(dimap, f, g))  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __first__(self) -> T.Any:  #41 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(first_)  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __second__(self) -> T.Any:  #43 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(second_)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __left__(self) -> T.Any:  #45 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(left_)  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __right__(self) -> T.Any:  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(right_)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __closed__(self) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(closed)  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __map__(self) -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(map_)  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __wander__(self, trav: T.Any) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(_coconut_partial(wander, trav))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __unfirst__(self) -> T.Any:  #55 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(unfirst)  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __unsecond__(self) -> T.Any:  #57 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(unsecond)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __unleft__(self) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(unleft)  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __unright__(self) -> T.Any:  #61 (line in Coconut source)
        return _coconut_tail_call_of(self.__within__)(unright)  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __loop__(self) -> T.Any:  #63 (line in Coconut source)
        return _coconut_tail_call_of(self.__unfirst__)()  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #63 (line in Coconut source)

class Rmapped():  #66 (line in Coconut source)
    """Base class that makes a Profunctor a Functor in its output."""  #67 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(ident, g, self)  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)

__all__ = ["Within", "Rmapped"]  #73 (line in Coconut source)
