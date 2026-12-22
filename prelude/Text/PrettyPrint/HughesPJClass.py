#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb58edb88

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Text/PrettyPrint/HughesPJClass.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.PrettyPrint.HughesPJClass: a type class for values that can be pretty
printed, by defining __pPrintPrec__(self, level, prec) (or just
__pPrint__(self)) to return a Doc.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
import collections.abc as _abc  #8 (line in Coconut source)
from fractions import Fraction as _Fraction  #9 (line in Coconut source)

from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.util import derivingOrd  #14 (line in Coconut source)
import prelude.Text.PrettyPrint.HughesPJ as _H  #15 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import *  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import brackets  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import comma  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import fsep  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import maybeParens  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import parens  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import punctuate  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import render  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import text  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import _coconut_op_U3c_U2b_U3e  #17 (line in Coconut source)


class PrettyLevel(_coconut.typing.NamedTuple("PrettyLevel", [("level", 'int')])):  #30 (line in Coconut source)
    """
    newtype PrettyLevel = PrettyLevel Int
    -- how much detail to show
    """  #34 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('level',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        level: int  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level',))  #30 (line in Coconut source)

derivingOrd(PrettyLevel)  #37 (line in Coconut source)

#: prettyNormal :: PrettyLevel
prettyNormal: PrettyLevel = PrettyLevel(0)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


class Pretty(T.Protocol):  #43 (line in Coconut source)
    """
    class Pretty a where
        pPrintPrec :: PrettyLevel -> Rational -> a -> Doc
    """  #47 (line in Coconut source)
    def __pPrintPrec__(self, level: PrettyLevel, prec: _coconut.typing.Union[int, _Fraction], /) -> _H.Doc:  #48 (line in Coconut source)
        ...  #48 (line in Coconut source)


#: appPrec :: Rational

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

_app_prec = 10  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _apply(level: PrettyLevel, prec: _coconut.typing.Union[int, _Fraction], name: str, x: T.Any) -> _H.Doc:  #55 (line in Coconut source)
    """A constructor and its argument, in parentheses if they're an argument themselves."""  #56 (line in Coconut source)
    return _coconut_tail_call_of(maybeParens)(prec > _app_prec, (_coconut_op_U3c_U2b_U3e)(text(name), pPrintPrec(level, _app_prec + 1, x)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply)  #55 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def pPrintPrec(level: PrettyLevel, prec: _coconut.typing.Union[int, _Fraction], x: T.Any) -> _H.Doc:  #60 (line in Coconut source)
        """
    pPrintPrec :: Pretty a => PrettyLevel -> Rational -> a -> Doc
    """  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('0 level, prec, x', {"level": 'PrettyLevel', "prec": '_coconut.typing.Union[int, _Fraction]', "x": 'T.Any', "return": '_H.Doc'})  #63 (line in Coconut source)
    def pPrintPrec(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """
    pPrintPrec :: Pretty a => PrettyLevel -> Rational -> a -> Doc
    """  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #60 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #60 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            _coconut_match_set_name_level = _coconut_sentinel  #65 (line in Coconut source)
            _coconut_match_set_name_prec = _coconut_sentinel  #65 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                level = _coconut_sentinel  #65 (line in Coconut source)
                prec = _coconut_sentinel  #65 (line in Coconut source)
                x = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prec")  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #65 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_0  #65 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_match_temp_1  #65 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                if _coconut_match_set_name_level is not _coconut_sentinel:  #65 (line in Coconut source)
                    level = _coconut_match_set_name_level  #65 (line in Coconut source)
                if _coconut_match_set_name_prec is not _coconut_sentinel:  #65 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #65 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__pPrintPrec__")):  #65 (line in Coconut source)
                _coconut_match_check_0 = False  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                    if TYPE_CHECKING:  #65 (line in Coconut source)
                        assert (defines)(x, "__pPrintPrec__")  #65 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__pPrintPrec__"))(level, prec)  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                x = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #66 (line in Coconut source)
                    x = _coconut_match_set_name_x  #66 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__pPrint__")):  #66 (line in Coconut source)
                _coconut_match_check_0 = False  #66 (line in Coconut source)

            if _coconut_match_check_0:  #66 (line in Coconut source)

                    if TYPE_CHECKING:  #66 (line in Coconut source)
                        assert (defines)(x, "__pPrint__")  #66 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__pPrint__"))()  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                x = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #67 (line in Coconut source)
                    x = _coconut_match_set_name_x  #67 (line in Coconut source)
            if _coconut_match_check_0 and not (x is None or x == ()):  #67 (line in Coconut source)
                _coconut_match_check_0 = False  #67 (line in Coconut source)

            if _coconut_match_check_0:  #67 (line in Coconut source)

                    if TYPE_CHECKING:  #67 (line in Coconut source)
                        assert x is None or x == ()  #67 (line in Coconut source)
                    return _coconut_tail_call_of(text)("()")  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            _coconut_match_set_name_prec = _coconut_sentinel  #68 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                prec = _coconut_sentinel  #68 (line in Coconut source)
                x = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prec")  #68 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (int, float)):  #68 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_temp_5  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                if _coconut_match_set_name_prec is not _coconut_sentinel:  #68 (line in Coconut source)
                    prec = _coconut_match_set_name_prec  #68 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)
            if _coconut_match_check_0 and not (not (isinstance)(x, bool)):  #68 (line in Coconut source)
                _coconut_match_check_0 = False  #68 (line in Coconut source)

            if _coconut_match_check_0:  #68 (line in Coconut source)

                    if TYPE_CHECKING:  #68 (line in Coconut source)
                        assert not (isinstance)(x, bool)  #68 (line in Coconut source)
                    return _coconut_tail_call_of(maybeParens)(prec > 6 and x < 0, text(show(x)))  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                x = _coconut_sentinel  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
            if _coconut_match_check_0 and not ((isinstance)(x, (bool, str, Ordering, Nothing))):  #71 (line in Coconut source)
                _coconut_match_check_0 = False  #71 (line in Coconut source)

            if _coconut_match_check_0:  #71 (line in Coconut source)

                    if TYPE_CHECKING:  #71 (line in Coconut source)
                        assert (isinstance)(x, (bool, str, Ordering, Nothing))  #71 (line in Coconut source)
                    return _coconut_tail_call_of(text)(show(x))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if not TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 3)  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Just)):  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                    level = _coconut_sentinel  #72 (line in Coconut source)
                    prec = _coconut_sentinel  #72 (line in Coconut source)
                    x = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs):  #72 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_args[1]  #72 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #72 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  #72 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    if _coconut_match_set_name_level is not _coconut_sentinel:  #72 (line in Coconut source)
                        level = _coconut_match_set_name_level  #72 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #72 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #72 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #72 (line in Coconut source)
                        x = _coconut_match_set_name_x  #72 (line in Coconut source)

            if _coconut_match_check_0:  #72 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(level, prec, "Just", x)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Left)):  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
                if TYPE_CHECKING:  #73 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                    level = _coconut_sentinel  #73 (line in Coconut source)
                    prec = _coconut_sentinel  #73 (line in Coconut source)
                    x = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #73 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_args[1]  #73 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left):  #73 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  #73 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #73 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    if _coconut_match_set_name_level is not _coconut_sentinel:  #73 (line in Coconut source)
                        level = _coconut_match_set_name_level  #73 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #73 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #73 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #73 (line in Coconut source)
                        x = _coconut_match_set_name_x  #73 (line in Coconut source)

            if _coconut_match_check_0:  #73 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(level, prec, "Left", x)  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[2], Right)):  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                    level = _coconut_sentinel  #74 (line in Coconut source)
                    prec = _coconut_sentinel  #74 (line in Coconut source)
                    x = _coconut_sentinel  #74 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs):  #74 (line in Coconut source)
                    _coconut_match_set_name_level = _coconut_match_args[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_prec = _coconut_match_args[1]  #74 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right):  #74 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    if _coconut_match_set_name_level is not _coconut_sentinel:  #74 (line in Coconut source)
                        level = _coconut_match_set_name_level  #74 (line in Coconut source)
                    if _coconut_match_set_name_prec is not _coconut_sentinel:  #74 (line in Coconut source)
                        prec = _coconut_match_set_name_prec  #74 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #74 (line in Coconut source)
                        x = _coconut_match_set_name_x  #74 (line in Coconut source)

            if _coconut_match_check_0:  #74 (line in Coconut source)

                    return _coconut_tail_call_of(_apply)(level, prec, "Right", x)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            _coconut_match_set_name_level = _coconut_sentinel  #75 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                level = _coconut_sentinel  #75 (line in Coconut source)
                xs = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #75 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_level is not _coconut_sentinel:  #75 (line in Coconut source)
                    level = _coconut_match_set_name_level  #75 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #75 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #75 (line in Coconut source)
            if _coconut_match_check_0 and not (type(xs) is tuple):  #75 (line in Coconut source)
                _coconut_match_check_0 = False  #75 (line in Coconut source)

            if _coconut_match_check_0:  #75 (line in Coconut source)

                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        assert type(xs) is tuple  #75 (line in Coconut source)
                    return _coconut_tail_call_of(parens)(_separated(level, xs))  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_level = _coconut_sentinel  #76 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                level = _coconut_sentinel  #76 (line in Coconut source)
                xs = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #76 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, _abc.Iterable):  #76 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_15  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_level is not _coconut_sentinel:  #76 (line in Coconut source)
                    level = _coconut_match_set_name_level  #76 (line in Coconut source)
                if _coconut_match_set_name_xs is not _coconut_sentinel:  #76 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #76 (line in Coconut source)

            if _coconut_match_check_0:  #76 (line in Coconut source)

                    return _coconut_tail_call_of(pPrintList)(level, xs)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

            if _coconut_match_check_0:  #77 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Pretty", x)  #77 (line in Coconut source)



        if _coconut_match_check_0 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pPrintPrec:', _coconut_match_args)  #60 (line in Coconut source)




@_coconut_tco  #80 (line in Coconut source)
def _separated(level: PrettyLevel, xs: _coconut.typing.Iterable[T.Any]) -> _H.Doc:  #80 (line in Coconut source)
    return _coconut_tail_call_of(fsep)(punctuate(comma, map(_coconut_partial(pPrintPrec, level, 0), xs)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #80 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def pPrintList(level: PrettyLevel, xs: _coconut.typing.Iterable[T.Any]) -> _H.Doc:  #84 (line in Coconut source)
    """
    pPrintList :: Pretty a => PrettyLevel -> [a] -> Doc
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(brackets)(_separated(level, xs))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrintList)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def pPrint(x: T.Any) -> _H.Doc:  #91 (line in Coconut source)
    """
    pPrint :: Pretty a => a -> Doc
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(pPrintPrec)(prettyNormal, 0, x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrint)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def prettyShow(x: T.Any) -> str:  #98 (line in Coconut source)
    """
    prettyShow :: Pretty a => a -> String
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(render)(pPrint(x))  #102 (line in Coconut source)


#: prettyParen :: Bool -> Doc -> Doc
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyShow)  #98 (line in Coconut source)


prettyParen: _coconut.typing.Callable[[bool, _H.Doc], _H.Doc] = maybeParens  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


__all__ = ["PrettyLevel", "Pretty", "pPrintPrec", "pPrint", "pPrintList", "prettyNormal", "prettyShow", "prettyParen"]  #109 (line in Coconut source)
__all__.extend(_H.__all__)  # NOQA (re-exported; pyright reads this form)  #119 (line in Coconut source)
