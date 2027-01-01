#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf169cf70

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.PrettyPrint.HughesPJ")  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import *  # NOQA (re-exported)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import brackets  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import comma  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import fsep  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import maybeParens  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import parens  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import punctuate  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import render  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import text  #17 (line in Coconut source)
from prelude.Text.PrettyPrint.HughesPJ import _coconut_op_U3c_U2b_U3e  #17 (line in Coconut source)


class PrettyLevel(_coconut.NamedTuple("PrettyLevel", [("level", 'int')])):  #30 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #48 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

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

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_x_0 = x  #65 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__pPrintPrec__"):  #69 (line in Coconut source)
            return method(_coconut_case_x_0, "__pPrintPrec__")(level, prec)  #70 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #71 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__pPrint__"):  #71 (line in Coconut source)
            return method(_coconut_case_x_1, "__pPrint__")()  #71 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #72 (line in Coconut source)
        if _coconut_case_x_2 is None or _coconut_case_x_2 == ():  #72 (line in Coconut source)
            return text("()")  #72 (line in Coconut source)
        _coconut_case_item_0 = x  #73 (line in Coconut source)
        if _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #73 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_3, bool):  #77 (line in Coconut source)
                return maybeParens(prec > 6 and _coconut_case_x_3 < 0, text(show(_coconut_case_x_3)))  #78 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #79 (line in Coconut source)
        if (isinstance)(_coconut_case_x_4, (bool, str, Ordering, Nothing)):  #79 (line in Coconut source)
            return text(show(_coconut_case_x_4))  #79 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #80 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #80 (line in Coconut source)
            return _apply(level, prec, "Just", _coconut_case_x_5)  #80 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #81 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #81 (line in Coconut source)
            return _apply(level, prec, "Left", _coconut_case_x_6)  #81 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #82 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #82 (line in Coconut source)
            return _apply(level, prec, "Right", _coconut_case_x_7)  #82 (line in Coconut source)
        _coconut_case_xs_0 = _coconut_sentinel  #83 (line in Coconut source)
        if type(_coconut_case_xs_0) is tuple:  #83 (line in Coconut source)
            return parens(_separated(level, _coconut_case_xs_0))  #83 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #84 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #84 (line in Coconut source)
            return pPrintList(level, _coconut_case_xs_1)  #84 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #85 (line in Coconut source)
        return noInstance("Pretty", _coconut_case_x_8)  #85 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('0 level, prec, x', {"level": 'PrettyLevel', "prec": '_coconut.typing.Union[int, _Fraction]', "x": 'T.Any', "return": '_H.Doc'})  #60 (line in Coconut source)
    def pPrintPrec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """
    pPrintPrec :: Pretty a => PrettyLevel -> Rational -> a -> Doc
    """  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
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
                level = _coconut_match_set_name_level  #65 (line in Coconut source)
                prec = _coconut_match_set_name_prec  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)
                if (defines)(x, "__pPrintPrec__"):  #69 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__pPrintPrec__"))(level, prec)  #70 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)
                if (defines)(x, "__pPrint__"):  #71 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__pPrint__"))()  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                x = _coconut_match_set_name_x  #72 (line in Coconut source)
                if x is None or x == ():  #72 (line in Coconut source)

                    return _coconut_tail_call_of(text)("()")  #72 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut_match_check_0 = False  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("prec" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prec")  #73 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_match_temp_5  #73 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (int, float)):  #73 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                prec = _coconut_match_set_name_prec  #73 (line in Coconut source)
                x = _coconut_match_set_name_x  #73 (line in Coconut source)
                if not (isinstance)(x, bool):  #77 (line in Coconut source)

                    return _coconut_tail_call_of(maybeParens)(prec > 6 and x < 0, text(show(x)))  #78 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_0 = False  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                if (isinstance)(x, (bool, str, Ordering, Nothing)):  #79 (line in Coconut source)

                    return _coconut_tail_call_of(text)(show(x))  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_match_args[1]  #80 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #80 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                level = _coconut_match_set_name_level  #80 (line in Coconut source)
                prec = _coconut_match_set_name_prec  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(level, prec, "Just", x)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_match_args[1]  #81 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #81 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #81 (line in Coconut source)
                        _coconut_match_check_0 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                level = _coconut_match_set_name_level  #81 (line in Coconut source)
                prec = _coconut_match_set_name_prec  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(level, prec, "Left", x)  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("level" not in _coconut_match_kwargs) and ("prec" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_set_name_prec = _coconut_match_args[1]  #82 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #82 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #82 (line in Coconut source)
                        _coconut_match_check_0 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                level = _coconut_match_set_name_level  #82 (line in Coconut source)
                prec = _coconut_match_set_name_prec  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)

                return _coconut_tail_call_of(_apply)(level, prec, "Right", x)  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #83 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                level = _coconut_match_set_name_level  #83 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #83 (line in Coconut source)
                if type(xs) is tuple:  #83 (line in Coconut source)

                    return _coconut_tail_call_of(parens)(_separated(level, xs))  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut_match_check_0 = False  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("level" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #84 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, _abc.Iterable):  #84 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_15  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                level = _coconut_match_set_name_level  #84 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #84 (line in Coconut source)

                return _coconut_tail_call_of(pPrintList)(level, xs)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Pretty", x)  #85 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pPrintPrec', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




@_coconut_tco  #88 (line in Coconut source)
def _separated(level: PrettyLevel, xs: _coconut.typing.Iterable[T.Any]) -> _H.Doc:  #88 (line in Coconut source)
    return _coconut_tail_call_of(fsep)(punctuate(comma, map(_coconut_partial(pPrintPrec, level, 0), xs)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_separated)  #88 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def pPrintList(level: PrettyLevel, xs: _coconut.typing.Iterable[T.Any]) -> _H.Doc:  #92 (line in Coconut source)
    """
    pPrintList :: Pretty a => PrettyLevel -> [a] -> Doc
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(brackets)(_separated(level, xs))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrintList)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def pPrint(x: T.Any) -> _H.Doc:  #99 (line in Coconut source)
    """
    pPrint :: Pretty a => a -> Doc
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(pPrintPrec)(prettyNormal, 0, x)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pPrint)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def prettyShow(x: T.Any) -> str:  #106 (line in Coconut source)
    """
    prettyShow :: Pretty a => a -> String
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(render)(pPrint(x))  #110 (line in Coconut source)


#: prettyParen :: Bool -> Doc -> Doc
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyShow)  #106 (line in Coconut source)


prettyParen: _coconut.typing.Callable[[bool, _H.Doc], _H.Doc] = maybeParens  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "PrettyLevel",  #118 (line in Coconut source)
    "Pretty",  #119 (line in Coconut source)
    "pPrintPrec",  #120 (line in Coconut source)
    "pPrint",  #121 (line in Coconut source)
    "pPrintList",  #122 (line in Coconut source)
    "prettyNormal",  #123 (line in Coconut source)
    "prettyShow",  #124 (line in Coconut source)
    "prettyParen"]  #125 (line in Coconut source)
__all__.extend(_H.__all__)  # NOQA (re-exported; pyright reads this form)  #127 (line in Coconut source)
