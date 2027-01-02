#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x95f4ffa8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/Multirow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Multirow (the HaTeX package): cells that are several
rows high.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Data.Maybe import maybe  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXArg  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #20 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import Pos  #21 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #22 (line in Coconut source)


#: multirowp :: PackageName
multirowp = "multirow"  #26 (line in Coconut source)


class _coconut_union_BigStrutsCount(_coconut.union_base):  #29 (line in Coconut source)
    """
    data BigStrutsCount = BigStruts Int | BigStrutsTop Int | BigStrutsBottom Int | BigStrutsTopBottom Int
    """  #32 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BigStruts], _coconut.typing.Type[BigStrutsTop], _coconut.typing.Type[BigStrutsBottom], _coconut.typing.Type[BigStrutsTopBottom]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BigStrutsCount]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('BigStruts', 'BigStrutsTop', 'BigStrutsBottom', 'BigStrutsTopBottom')  #29 (line in Coconut source)

    def __render__(self: BigStrutsCount) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        _coconut_case_match_to_0 = self  #39 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #40 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #40 (line in Coconut source)
            n = _coconut.unmatched  #40 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, BigStruts):  #40 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BigStruts and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BigStruts, 'BigStruts', 1)  #40 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #40 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0[0]  #40 (line in Coconut source)
                _coconut_case_match_check_0 = True  #40 (line in Coconut source)
        if _coconut_case_match_check_0:  #40 (line in Coconut source)
            n = _coconut_match_set_name_n  #40 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #40 (line in Coconut source)
            return str(n)  #40 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #41 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #41 (line in Coconut source)
                n = _coconut.unmatched  #41 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, BigStrutsTop):  #41 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BigStrutsTop and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BigStrutsTop, 'BigStrutsTop', 1)  #41 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #41 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[0]  #41 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_case_match_check_0:  #41 (line in Coconut source)
                n = _coconut_match_set_name_n  #41 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
                return f"t{n}"  #41 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #42 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #42 (line in Coconut source)
                n = _coconut.unmatched  #42 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, BigStrutsBottom):  #42 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BigStrutsBottom and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BigStrutsBottom, 'BigStrutsBottom', 1)  #42 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #42 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2[0]  #42 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_case_match_check_0:  #42 (line in Coconut source)
                n = _coconut_match_set_name_n  #42 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #42 (line in Coconut source)
                return f"b{n}"  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #43 (line in Coconut source)
                n = _coconut.unmatched  #43 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, BigStrutsTopBottom):  #43 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is BigStrutsTopBottom and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, BigStrutsTopBottom, 'BigStrutsTopBottom', 1)  #43 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #43 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_case_match_check_0:  #43 (line in Coconut source)
                n = _coconut_match_set_name_n  #43 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
                return f"tb{n}"  #43 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, BigStruts) or _coconut.isinstance(_coconut_case_match_to_0, BigStrutsTop) or _coconut.isinstance(_coconut_case_match_to_0, BigStrutsBottom) or _coconut.isinstance(_coconut_case_match_to_0, BigStrutsTopBottom):  #39 (line in Coconut source)
                    _coconut.match_already_handled()  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #39 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #39 (line in Coconut source)

        raise _coconut_MatchError('def __render__(self) -> str = match self:', _coconut_case_match_to_0)  #39 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BigStrutsCount = _coconut.class_named(_coconut_py_str('BigStrutsCount'))(_coconut_union_BigStrutsCount)  #29 (line in Coconut source)
class BigStruts(_coconut_union_BigStrutsCount, _coconut.NamedTuple("BigStruts", [("n", 'int')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('n',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        n: int  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #33 (line in Coconut source)
class BigStrutsTop(_coconut_union_BigStrutsCount, _coconut.NamedTuple("BigStrutsTop", [("n", 'int')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('n',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        n: int  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #34 (line in Coconut source)
class BigStrutsBottom(_coconut_union_BigStrutsCount, _coconut.NamedTuple("BigStrutsBottom", [("n", 'int')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('n',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        n: int  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #35 (line in Coconut source)
class BigStrutsTopBottom(_coconut_union_BigStrutsCount, _coconut.NamedTuple("BigStrutsTopBottom", [("n", 'int')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('n',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        n: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #36 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    BigStrutsCount: _coconut.typing.TypeAlias = BigStruts | BigStrutsTop | BigStrutsBottom | BigStrutsTopBottom  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_BigStrutsCount.__union_variants__ = (BigStruts, BigStrutsTop, BigStrutsBottom, BigStrutsTopBottom)  #29 (line in Coconut source)
    _coconut_union_BigStrutsCount.__union__ = _coconut_union_BigStrutsCount  #29 (line in Coconut source)
    BigStrutsCount = _coconut_union_BigStrutsCount  #29 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def _optional(mx: Maybe[T.Any]) -> _coconut.typing.Sequence[TeXArg]:  #46 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((), lambda x: (OptArg(rendertex(x)),), mx)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #46 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut.typing.overload  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def multirow(pos: Maybe[Pos], rows: float, struts: Maybe[BigStrutsCount], width: Measure, up: Maybe[Measure], *ls: Inline) -> LaTeX:  #49 (line in Coconut source)
        """
    multirow :: LaTeXC l => Maybe Pos -> Double -> Maybe BigStrutsCount -> Measure -> Maybe Measure -> l -> l
    -- where the text is vertically, how many rows there are, how many bigstruts are in
    --  them, the text's width (or CustomMeasure("*")), and how much it's raised
    """  #49 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
    @_coconut.typing.overload  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def multirow(pos: Maybe[Pos], rows: float, struts: Maybe[BigStrutsCount], width: Measure, up: Maybe[Measure], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #49 (line in Coconut source)
        """
    multirow :: LaTeXC l => Maybe Pos -> Double -> Maybe BigStrutsCount -> Measure -> Maybe Measure -> l -> l
    -- where the text is vertically, how many rows there are, how many bigstruts are in
    --  them, the text's width (or CustomMeasure("*")), and how much it's raised
    """  #49 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def multirow(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    multirow :: LaTeXC l => Maybe Pos -> Double -> Maybe BigStrutsCount -> Measure -> Maybe Measure -> l -> l
    -- where the text is vertically, how many rows there are, how many bigstruts are in
    --  them, the text's width (or CustomMeasure("*")), and how much it's raised
    """  #49 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('0 pos, rows, struts, width, up, *ls')  #49 (line in Coconut source)
    def multirow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    multirow :: LaTeXC l => Maybe Pos -> Double -> Maybe BigStrutsCount -> Measure -> Maybe Measure -> l -> l
    -- where the text is vertically, how many rows there are, how many bigstruts are in
    --  them, the text's width (or CustomMeasure("*")), and how much it's raised
    """  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len >= 5 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("pos" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rows" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("struts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("up" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[5:]  #71 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pos")  #71 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rows")  #71 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("struts")  #71 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("width")  #71 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("up")  #71 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_4  #71 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_match_temp_5  #71 (line in Coconut source)
                _coconut_match_set_name_struts = _coconut_match_temp_6  #71 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_7  #71 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_match_temp_8  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #71 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #71 (line in Coconut source)
                struts = _coconut_match_set_name_struts  #71 (line in Coconut source)
                width = _coconut_match_set_name_width  #71 (line in Coconut source)
                up = _coconut_match_set_name_up  #71 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #71 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(  #71 (line in Coconut source)
                    lambda l: TeXComm(  #72 (line in Coconut source)
                        "multirow", (  #73 (line in Coconut source)
                            *_optional(pos),  #75 (line in Coconut source)
                            FixArg(rendertex(rows)),  #76 (line in Coconut source)
                            *_optional(struts),  #77 (line in Coconut source)
                            FixArg(rendertex(width)),  #78 (line in Coconut source)
                            *_optional(up),  #79 (line in Coconut source)
                            FixArg(l))), *ls)  #80 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def multirow', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




__all__ = [  #87 (line in Coconut source)
    "BigStruts",  #88 (line in Coconut source)
    "BigStrutsBottom",  #89 (line in Coconut source)
    "BigStrutsCount",  #90 (line in Coconut source)
    "BigStrutsTop",  #91 (line in Coconut source)
    "BigStrutsTopBottom",  #92 (line in Coconut source)
    "multirow",  #93 (line in Coconut source)
    "multirowp"]  #94 (line in Coconut source)
