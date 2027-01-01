#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x376ef4b8

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Text/Digestive/Form/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.Form.Internal: forms as trees, and how to look things up in
them and work them out.

A form that has been through toFormTree has no Effectful in it any more.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.foldable import mapM  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Field  #15 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import Singleton  #15 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import evalField  #15 (line in Coconut source)
from prelude.Text.Digestive.Form.Field import fieldMapView  #15 (line in Coconut source)
from prelude.Text.Digestive.Types import Env  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import Error  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import FormInput  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import Method  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import Path  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import Result  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import Success  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import fromPath  #18 (line in Coconut source)
from prelude.Text.Digestive.Types import resultMapError  #18 (line in Coconut source)



@deriving(Ord)  #25 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Metadata'))  #26 (line in Coconut source)
class _coconut_union_Metadata(_coconut.union_base):  #26 (line in Coconut source)
    """
    data Metadata = Disabled
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[Disabled], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Metadata]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Disabled',)  #26 (line in Coconut source)
class Disabled(_coconut_union_Metadata, _coconut.collections.namedtuple("Disabled", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



#: a path to something that was sent, and that
if TYPE_CHECKING:  #26 (line in Coconut source)
    Metadata: _coconut.typing.TypeAlias = Disabled  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_Metadata.__union_variants__ = (Disabled,)  #26 (line in Coconut source)
    _coconut_union_Metadata.__union__ = _coconut_union_Metadata  #26 (line in Coconut source)
    Metadata = _coconut_union_Metadata  #26 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    Inputs = _coconut.TypeAliasType("Inputs", 'T.List[(_coconut.typing.Tuple[Path, FormInput])]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Inputs = _coconut_type_alias('Inputs', 'T.List[(_coconut.typing.Tuple[Path, FormInput])]', _coconut.globals())  #34 (line in Coconut source)



_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Form: 'Form[_coconut.typing.Any, _coconut.typing.Any]'  #37 (line in Coconut source)
class _coconut_union_Form(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #37 (line in Coconut source)
    """
    type Form v m a
    -- something that can be shown as a form, and that makes an a of what's
    --  sent. Its errors are vs, and its validations can be in any monad, m,
    --  which isn't part of the type here. It's an Applicative
    """  #43 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Form[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Form[_coconut.typing.Any, _coconut.typing.Any]]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('_Ref', '_Lone', '_Ap', '_Map', '_Effectful', '_List', '_Metadata', '_Missing')  #37 (line in Coconut source)

    @staticmethod  #54 (line in Coconut source)
    def __pure__(x: T.Any) -> Form[T.Any, T.Any]:  #55 (line in Coconut source)
        return _Lone(Singleton(x))  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[_Ref[_coconut_typevar_V_0, _coconut_typevar_A_0], _Lone[_coconut_typevar_V_0, _coconut_typevar_A_0], _Ap[_coconut_typevar_V_0, _coconut_typevar_A_0], _Map[_coconut_typevar_V_0, _coconut_typevar_A_0], _Effectful[_coconut_typevar_V_0, _coconut_typevar_A_0], _List[_coconut_typevar_V_0, _coconut_typevar_A_0], _Metadata[_coconut_typevar_V_0, _coconut_typevar_A_0], _Missing[_coconut_typevar_V_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Form[_coconut_typevar_V_0, _coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
        return _coconut_tail_call_of(transform)(_coconut_base_compose(func, (Success, 0, False), (pure, 0, False)), self)  #58 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Ref[_coconut_typevar_V_0, _coconut_typevar_A_0], _Lone[_coconut_typevar_V_0, _coconut_typevar_A_0], _Ap[_coconut_typevar_V_0, _coconut_typevar_A_0], _Map[_coconut_typevar_V_0, _coconut_typevar_A_0], _Effectful[_coconut_typevar_V_0, _coconut_typevar_A_0], _List[_coconut_typevar_V_0, _coconut_typevar_A_0], _Metadata[_coconut_typevar_V_0, _coconut_typevar_A_0], _Missing[_coconut_typevar_V_0, _coconut_typevar_A_0]], other: T.Any) -> Form[_coconut_typevar_V_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return _Ap(  #60 (line in Coconut source)
            self, (asTypeOf)(other, self))  #61 (line in Coconut source)


    def __show__(self: _coconut.typing.Union[_Ref[_coconut_typevar_V_0, _coconut_typevar_A_0], _Lone[_coconut_typevar_V_0, _coconut_typevar_A_0], _Ap[_coconut_typevar_V_0, _coconut_typevar_A_0], _Map[_coconut_typevar_V_0, _coconut_typevar_A_0], _Effectful[_coconut_typevar_V_0, _coconut_typevar_A_0], _List[_coconut_typevar_V_0, _coconut_typevar_A_0], _Metadata[_coconut_typevar_V_0, _coconut_typevar_A_0], _Missing[_coconut_typevar_V_0, _coconut_typevar_A_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        return "".join([line + "\n" for line in _shown(self)])  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #37 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Form = _coconut.class_named(_coconut_py_str('Form'))(_coconut_union_Form)  #37 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields__Ref(_coconut.typing.Tuple['str', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #44 (line in Coconut source)
        __match_args__ = ('ref', 'form')  #44 (line in Coconut source)
        def __new__(cls, ref: 'str', form: 'T.Any') -> '_Ref[_coconut.typing.Any, _coconut.typing.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def ref(self) -> 'str':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def form(self) -> 'T.Any':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields__Ref(_coconut.NamedTuple("_Ref", [("ref", 'str'), ("form", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class _Ref(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Ref[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('ref', 'form')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        ref: str  #44 (line in Coconut source)
        form: T.Any  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, form,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'form'))  #44 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields__Lone(_coconut.typing.Tuple['Field'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('field',)  #45 (line in Coconut source)
        def __new__(cls, field: 'Field') -> '_Lone[_coconut.typing.Any, _coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def field(self) -> 'Field':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields__Lone(_coconut.NamedTuple("_Lone", [("field", 'Field')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class _Lone(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Lone[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('field',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        field: Field  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field',))  #45 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #46 (line in Coconut source)
        __match_args__ = ('func', 'arg')  #46 (line in Coconut source)
        def __new__(cls, func: 'T.Any', arg: 'T.Any') -> '_Ap[_coconut.typing.Any, _coconut.typing.Any]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def func(self) -> 'T.Any':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def arg(self) -> 'T.Any':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.NamedTuple("_Ap", [("func", 'T.Any'), ("arg", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class _Ap(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Ap[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        func: T.Any  #46 (line in Coconut source)
        arg: T.Any  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #46 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #47 (line in Coconut source)
        __match_args__ = ('func', 'form')  #47 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[T.Any], T.Any]', form: 'T.Any') -> '_Map[_coconut.typing.Any, _coconut.typing.Any]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def form(self) -> 'T.Any':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields__Map(_coconut.NamedTuple("_Map", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("form", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class _Map(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Map[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('func', 'form')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #47 (line in Coconut source)
        form: T.Any  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, form,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'form'))  #47 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields__Effectful(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __match_args__ = ('make',)  #48 (line in Coconut source)
        def __new__(cls, make: 'T.Any') -> '_Effectful[_coconut.typing.Any, _coconut.typing.Any]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def make(self) -> 'T.Any':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields__Effectful(_coconut.NamedTuple("_Effectful", [("make", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class _Effectful(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Effectful[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('make',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        make: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (make,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('make',))  #48 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields__List(_coconut.typing.Tuple['T.Any', '_coconut.typing.Sequence[T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('single', 'defaults', 'indices')  #49 (line in Coconut source)
        def __new__(cls, single: 'T.Any', defaults: '_coconut.typing.Sequence[T.Any]', indices: 'T.Any') -> '_List[_coconut.typing.Any, _coconut.typing.Any]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def single(self) -> 'T.Any':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def defaults(self) -> '_coconut.typing.Sequence[T.Any]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def indices(self) -> 'T.Any':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields__List(_coconut.NamedTuple("_List", [("single", 'T.Any'), ("defaults", '_coconut.typing.Sequence[T.Any]'), ("indices", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class _List(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__List[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('single', 'defaults', 'indices')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        single: T.Any  #49 (line in Coconut source)
        defaults: _coconut.typing.Sequence[T.Any]  #49 (line in Coconut source)
        indices: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (single, defaults, indices,) = _coconut.data_field_getters(3)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('single', 'defaults', 'indices'))  #49 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields__Metadata(_coconut.typing.Tuple['_coconut.typing.Sequence[Metadata]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('metadata', 'form')  #50 (line in Coconut source)
        def __new__(cls, metadata: '_coconut.typing.Sequence[Metadata]', form: 'T.Any') -> '_Metadata[_coconut.typing.Any, _coconut.typing.Any]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def metadata(self) -> '_coconut.typing.Sequence[Metadata]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def form(self) -> 'T.Any':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields__Metadata(_coconut.NamedTuple("_Metadata", [("metadata", '_coconut.typing.Sequence[Metadata]'), ("form", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class _Metadata(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Metadata[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('metadata', 'form')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        metadata: _coconut.typing.Sequence[Metadata]  #50 (line in Coconut source)
        form: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (metadata, form,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('metadata', 'form'))  #50 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields__Missing(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #51 (line in Coconut source)
        __match_args__ = ('message',)  #51 (line in Coconut source)
        def __new__(cls, message: 'str') -> '_Missing[_coconut.typing.Any, _coconut.typing.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def message(self) -> 'str':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields__Missing(_coconut.NamedTuple("_Missing", [("message", 'str')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class _Missing(_coconut_union_Form[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields__Missing[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('message',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        message: str  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #51 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    Form: _coconut.typing.TypeAlias = _coconut.typing.Union[_Ref[_coconut_typevar_V_0, _coconut_typevar_A_0], _Lone[_coconut_typevar_V_0, _coconut_typevar_A_0], _Ap[_coconut_typevar_V_0, _coconut_typevar_A_0], _Map[_coconut_typevar_V_0, _coconut_typevar_A_0], _Effectful[_coconut_typevar_V_0, _coconut_typevar_A_0], _List[_coconut_typevar_V_0, _coconut_typevar_A_0], _Metadata[_coconut_typevar_V_0, _coconut_typevar_A_0], _Missing[_coconut_typevar_V_0, _coconut_typevar_A_0]]  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_Form.__union_variants__ = (_Ref, _Lone, _Ap, _Map, _Effectful, _List, _Metadata, _Missing)  #37 (line in Coconut source)
    _coconut_union_Form.__union__ = _coconut_union_Form  #37 (line in Coconut source)
    Form = _coconut_union_Form  #37 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    def _shown(form: Form) -> T.List[str]:  #67 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #67 (line in Coconut source)
            if _coconut.isinstance(form, _Ref) or _coconut.isinstance(form, _Lone) or _coconut.isinstance(form, _Ap) or _coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Effectful) or _coconut.isinstance(form, _List) or _coconut.isinstance(form, _Metadata) or _coconut.isinstance(form, _Missing):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(form)  #67 (line in Coconut source)
        if _coconut.isinstance(form, _Ref):  #69 (line in Coconut source)
            ref = form.ref  #69 (line in Coconut source)
            _coconut_case_form_0 = form.form  #69 (line in Coconut source)
            return [f"Ref {show(ref)}",] + _indented(_coconut_case_form_0)  #69 (line in Coconut source)
        if _coconut.isinstance(form, _Lone):  #70 (line in Coconut source)
            field = form.field  #70 (line in Coconut source)
            return [f"Pure ({show(field)})",]  #70 (line in Coconut source)
        if _coconut.isinstance(form, _Ap):  #71 (line in Coconut source)
            _coconut_case_f_0 = form.func  #71 (line in Coconut source)
            x = form.arg  #71 (line in Coconut source)
            return ["App",] + _indented(_coconut_case_f_0) + _indented(x)  #71 (line in Coconut source)
        if _coconut.isinstance(form, _Map):  #72 (line in Coconut source)
            _coconut_case_form_1 = form.form  #72 (line in Coconut source)
            return ["Map _",] + _indented(_coconut_case_form_1)  #72 (line in Coconut source)
        if _coconut.isinstance(form, _Effectful):  #73 (line in Coconut source)
            return ["Monadic",]  #73 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #74 (line in Coconut source)
            indices = form.indices  #74 (line in Coconut source)
            return ["List <defaults>",] + _indented(indices)  #74 (line in Coconut source)
        if _coconut.isinstance(form, _Metadata):  #75 (line in Coconut source)
            metadata = form.metadata  #75 (line in Coconut source)
            _coconut_case_form_2 = form.form  #75 (line in Coconut source)
            return [f"Metadata {show(list(metadata))}",] + _indented(_coconut_case_form_2)  #76 (line in Coconut source)
        if _coconut.isinstance(form, _Missing):  #77 (line in Coconut source)
            message = form.message  #77 (line in Coconut source)
            return [message,]  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_match_params('1 form', {"form": 'Form', "return": 'T.List[str]'})  #67 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Ref):  #69 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Ref and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _Ref, '_Ref', 2)  #69 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_1[0]  #69 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_1[1]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #69 (line in Coconut source)
                form = _coconut_match_set_name_form  #69 (line in Coconut source)

                return [f"Ref {show(ref)}",] + _indented(form)  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Lone):  #70 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Lone and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Lone, '_Lone', 1)  #70 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_3[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                field = _coconut_match_set_name_field  #70 (line in Coconut source)

                return [f"Pure ({show(field)})",]  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Ap):  #71 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Ap and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, _Ap, '_Ap', 2)  #71 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_5[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                f = _coconut_match_set_name_f  #71 (line in Coconut source)
                x = _coconut_match_set_name_x  #71 (line in Coconut source)

                return ["App",] + _indented(f) + _indented(x)  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Map):  #72 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Map and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Map, '_Map', 2)  #72 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_7[1]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                form = _coconut_match_set_name_form  #72 (line in Coconut source)

                return ["Map _",] + _indented(form)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Effectful):  #73 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Effectful and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _Effectful, '_Effectful', 1)  #73 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)

                return ["Monadic",]  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _List):  #74 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _List and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _List, '_List', 3)  #74 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_indices = _coconut_match_temp_11[2]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                indices = _coconut_match_set_name_indices  #74 (line in Coconut source)

                return ["List <defaults>",] + _indented(indices)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Metadata):  #75 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Metadata and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, _Metadata, '_Metadata', 2)  #75 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_metadata = _coconut_match_temp_13[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_13[1]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                metadata = _coconut_match_set_name_metadata  #75 (line in Coconut source)
                form = _coconut_match_set_name_form  #75 (line in Coconut source)

                return [f"Metadata {show(list(metadata))}",] + _indented(form)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Missing):  #77 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Missing and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, _Missing, '_Missing', 1)  #77 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_15[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                message = _coconut_match_set_name_message  #77 (line in Coconut source)

                return [message,]  #77 (line in Coconut source)



        if _coconut_match_check_0 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




def _indented(form: Form) -> T.List[str]:  #80 (line in Coconut source)
    return ["  " + line for line in _shown(form)]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #80 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    _coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #83 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #83 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #83 (line in Coconut source)
    def transform(func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], form: Form[_coconut_typevar_V_1, _coconut_typevar_A_1]) -> Form[_coconut_typevar_V_1, _coconut_typevar_B_1]:  #83 (line in Coconut source)
        """
    transform :: (Monad m, Monoid v) => (a -> m (Result v b)) -> FormTree t v m a -> FormTree t v m b
    """  #83 (line in Coconut source)

        if _coconut.isinstance(form, _Map):  #88 (line in Coconut source)
            before = form.func  #88 (line in Coconut source)
            _coconut_case_form_3 = form.form  #88 (line in Coconut source)
            return _Map(lambda x: (_then)(before(x), func), _coconut_case_form_3)  #88 (line in Coconut source)
        return _Map(func, form)  #89 (line in Coconut source)


else:  #83 (line in Coconut source)
    @_coconut_match_params('0 func, form')  #83 (line in Coconut source)
    def transform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    transform :: (Monad m, Monoid v) => (a -> m (Result v b)) -> FormTree t v m a -> FormTree t v m b
    """  #83 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_1:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Map):  #88 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Map and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, _Map, '_Map', 2)  #88 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_17[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_17[1]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                func = _coconut_match_set_name_func  #88 (line in Coconut source)
                before = _coconut_match_set_name_before  #88 (line in Coconut source)
                form = _coconut_match_set_name_form  #88 (line in Coconut source)

                return _Map(lambda x: (_then)(before(x), func), form)  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("form" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("form")  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #89 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_19  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                form = _coconut_match_set_name_form  #89 (line in Coconut source)

                return _Map(func, form)  #89 (line in Coconut source)



        if _coconut_match_check_1 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transform[V, A, B]', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




@_coconut_tco  #92 (line in Coconut source)
def _then(result: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #92 (line in Coconut source)
    """Goes on with the value of a Result in a monad, if it isn't an Error."""  #93 (line in Coconut source)
    return _coconut_tail_call_of((bind))(result, (lambda r: func(r.x) if (isinstance)(r, Success) else pure(r)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #92 (line in Coconut source)


def monadic(m: T.Any) -> Form[T.Any, T.Any]:  #97 (line in Coconut source)
    """
    monadic :: m (Form v m a) -> Form v m a
    """  #100 (line in Coconut source)
    return _Effectful(m)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadic)  #97 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def toFormTree(form: Form) -> T.Any:  #104 (line in Coconut source)
        """
    toFormTree :: Monad m => Form v m a -> m (FormTree Identity v m a)
    -- finds out what the monadic parts of a form are
    """  #104 (line in Coconut source)

        if _coconut.isinstance(form, _Ref):  #110 (line in Coconut source)
            ref = form.ref  #110 (line in Coconut source)
            _coconut_case_form_4 = form.form  #110 (line in Coconut source)
            return fmap(_coconut_partial(_Ref, ref), toFormTree(_coconut_case_form_4))  #110 (line in Coconut source)
        if _coconut.isinstance(form, _Ap):  #111 (line in Coconut source)
            f = form.func  #111 (line in Coconut source)
            x = form.arg  #111 (line in Coconut source)
            return liftA2(_Ap, toFormTree(f), toFormTree(x))  #111 (line in Coconut source)
        if _coconut.isinstance(form, _Map):  #112 (line in Coconut source)
            func = form.func  #112 (line in Coconut source)
            _coconut_case_form_5 = form.form  #112 (line in Coconut source)
            return fmap(_coconut_partial(_Map, func), toFormTree(_coconut_case_form_5))  #112 (line in Coconut source)
        if _coconut.isinstance(form, _Effectful):  #113 (line in Coconut source)
            m = form.make  #113 (line in Coconut source)
            return (bind)(m, toFormTree)  #113 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #114 (line in Coconut source)
            single = form.single  #114 (line in Coconut source)
            defaults = form.defaults  #114 (line in Coconut source)
            indices = form.indices  #114 (line in Coconut source)
            return (bind)(mapM(toFormTree, [single, *defaults]), (lambda made: fmap(  #115 (line in Coconut source)
                _coconut_partial(_List, made[0], made[1:]), toFormTree(indices))))  #116 (line in Coconut source)
        if _coconut.isinstance(form, _Metadata):  #118 (line in Coconut source)
            metadata = form.metadata  #118 (line in Coconut source)
            _coconut_case_form_6 = form.form  #118 (line in Coconut source)
            return fmap(_coconut_partial(_Metadata, metadata), toFormTree(_coconut_case_form_6))  #118 (line in Coconut source)
        return pure(form)  #119 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 form', {"form": 'Form', "return": 'T.Any'})  #104 (line in Coconut source)
    def toFormTree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    toFormTree :: Monad m => Form v m a -> m (FormTree Identity v m a)
    -- finds out what the monadic parts of a form are
    """  #104 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, _Ref):  #110 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Ref and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, _Ref, '_Ref', 2)  #110 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_21[0]  #110 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_21[1]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #110 (line in Coconut source)
                form = _coconut_match_set_name_form  #110 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_Ref, ref), toFormTree(form))  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Ap):  #111 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Ap and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, _Ap, '_Ap', 2)  #111 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_23[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                f = _coconut_match_set_name_f  #111 (line in Coconut source)
                x = _coconut_match_set_name_x  #111 (line in Coconut source)

                return _coconut_tail_call_of(liftA2)(_Ap, toFormTree(f), toFormTree(x))  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Map):  #112 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _Map and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, _Map, '_Map', 2)  #112 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_25[0]  #112 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_25[1]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                func = _coconut_match_set_name_func  #112 (line in Coconut source)
                form = _coconut_match_set_name_form  #112 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_Map, func), toFormTree(form))  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Effectful):  #113 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Effectful and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, _Effectful, '_Effectful', 1)  #113 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_27[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                m = _coconut_match_set_name_m  #113 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, toFormTree)  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _List):  #114 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _List and _coconut.len(_coconut_match_temp_28) == 3 else _coconut_match_data_fields(_coconut_match_temp_28, _List, '_List', 3)  #114 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_single = _coconut_match_temp_29[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_defaults = _coconut_match_temp_29[1]  #114 (line in Coconut source)
                        _coconut_match_set_name_indices = _coconut_match_temp_29[2]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                single = _coconut_match_set_name_single  #114 (line in Coconut source)
                defaults = _coconut_match_set_name_defaults  #114 (line in Coconut source)
                indices = _coconut_match_set_name_indices  #114 (line in Coconut source)

                return _coconut_tail_call_of((bind))(mapM(toFormTree, [single, *defaults]), (lambda made: fmap(  #115 (line in Coconut source)
                    _coconut_partial(_List, made[0], made[1:]), toFormTree(indices))))  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, _Metadata):  #118 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Metadata and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, _Metadata, '_Metadata', 2)  #118 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_metadata = _coconut_match_temp_31[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_31[1]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                metadata = _coconut_match_set_name_metadata  #118 (line in Coconut source)
                form = _coconut_match_set_name_form  #118 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_Metadata, metadata), toFormTree(form))  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #119 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_32  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                form = _coconut_match_set_name_form  #119 (line in Coconut source)

                return _coconut_tail_call_of(pure)(form)  #119 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toFormTree', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def children(form: Form) -> _coconut.typing.Sequence[Form]:  #122 (line in Coconut source)
        """
    children :: FormTree Identity v m a -> [SomeForm v m]
    -- the parts of the topmost <*> or list
    """  #122 (line in Coconut source)

        if (_coconut.isinstance(form, _Ref) or _coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Metadata)):  #128 (line in Coconut source)
            _coconut_case_form_7 = _coconut_sentinel  #128 (line in Coconut source)
            return children(_coconut_case_form_7)  #128 (line in Coconut source)
        if _coconut.isinstance(form, _Ap):  #129 (line in Coconut source)
            f = form.func  #129 (line in Coconut source)
            x = form.arg  #129 (line in Coconut source)
            return [f, x]  #129 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #130 (line in Coconut source)
            indices = form.indices  #130 (line in Coconut source)
            return [indices,]  #130 (line in Coconut source)
        if _coconut.isinstance(form, _Missing):  #131 (line in Coconut source)
            message = form.message  #131 (line in Coconut source)
            return error(message)  #131 (line in Coconut source)
        return []  #132 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('1 form', {"form": 'Form', "return": '_coconut.typing.Sequence[Form]'})  #122 (line in Coconut source)
    def children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    children :: FormTree Identity v m a -> [SomeForm v m]
    -- the parts of the topmost <*> or list
    """  #122 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #122 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #122 (line in Coconut source)
        while True:  #122 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #122 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
            if not _coconut_match_check_3:  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_3 = True  #128 (line in Coconut source)
                if _coconut_match_check_3:  #128 (line in Coconut source)
                    _coconut_match_check_3 = False  #128 (line in Coconut source)
                    if not _coconut_match_check_3:  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, _Ref):  #128 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _Ref and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, _Ref, '_Ref', 2)  #128 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #128 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_34[1]  #128 (line in Coconut source)
                                _coconut_match_check_3 = True  #128 (line in Coconut source)
                        if _coconut_match_check_3:  #128 (line in Coconut source)
                            form = _coconut_match_set_name_form  #128 (line in Coconut source)

                    if not _coconut_match_check_3:  #128 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, _Map):  #128 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is _Map and _coconut.len(_coconut_match_temp_35) == 2 else _coconut_match_data_fields(_coconut_match_temp_35, _Map, '_Map', 2)  #128 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #128 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_36[1]  #128 (line in Coconut source)
                                _coconut_match_check_3 = True  #128 (line in Coconut source)
                        if _coconut_match_check_3:  #128 (line in Coconut source)
                            form = _coconut_match_set_name_form  #128 (line in Coconut source)

                    if not _coconut_match_check_3:  #128 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_33  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, _Metadata):  #128 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _Metadata and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, _Metadata, '_Metadata', 2)  #128 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #128 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_38[1]  #128 (line in Coconut source)
                                _coconut_match_check_3 = True  #128 (line in Coconut source)
                        if _coconut_match_check_3:  #128 (line in Coconut source)
                            form = _coconut_match_set_name_form  #128 (line in Coconut source)

                if _coconut_match_check_3:  #128 (line in Coconut source)

                    try:  #128 (line in Coconut source)
                        _coconut_tre_check_0 = children is _coconut_recursive_func_0  #128 (line in Coconut source)
                    except _coconut.NameError:  #128 (line in Coconut source)
                        _coconut_tre_check_0 = False  #128 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #128 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(form)  #128 (line in Coconut source)
                        continue  #128 (line in Coconut source)
                    else:  #128 (line in Coconut source)
                        return _coconut_tail_call_of(children)(form)  #128 (line in Coconut source)


            if not _coconut_match_check_3:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, _Ap):  #129 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Ap and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, _Ap, '_Ap', 2)  #129 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_40[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_40[1]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_3 = True  #129 (line in Coconut source)
                if _coconut_match_check_3:  #129 (line in Coconut source)
                    f = _coconut_match_set_name_f  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    return [f, x]  #129 (line in Coconut source)

            if not _coconut_match_check_3:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, _List):  #130 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is _List and _coconut.len(_coconut_match_temp_41) == 3 else _coconut_match_data_fields(_coconut_match_temp_41, _List, '_List', 3)  #130 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_indices = _coconut_match_temp_42[2]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_3 = True  #130 (line in Coconut source)
                if _coconut_match_check_3:  #130 (line in Coconut source)
                    indices = _coconut_match_set_name_indices  #130 (line in Coconut source)

                    return [indices,]  #130 (line in Coconut source)

            if not _coconut_match_check_3:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #131 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, _Missing):  #131 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is _Missing and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, _Missing, '_Missing', 1)  #131 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #131 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_44[0]  #131 (line in Coconut source)
                            if not _coconut_match_kwargs:  #131 (line in Coconut source)
                                _coconut_match_check_3 = True  #131 (line in Coconut source)
                if _coconut_match_check_3:  #131 (line in Coconut source)
                    message = _coconut_match_set_name_message  #131 (line in Coconut source)

                    return _coconut_tail_call_of(error)(message)  #131 (line in Coconut source)

            if not _coconut_match_check_3:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_3 = True  #132 (line in Coconut source)
                if _coconut_match_check_3:  #132 (line in Coconut source)

                    return []  #132 (line in Coconut source)



            if _coconut_match_check_3 is False:  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def children', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
            return None  #122 (line in Coconut source)

    _coconut_recursive_func_0 = children  #122 (line in Coconut source)



_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #135 (line in Coconut source)

def ref(name: str, form: Form[_coconut_typevar_V_2, _coconut_typevar_A_2]) -> Form[_coconut_typevar_V_2, _coconut_typevar_A_2]:  #135 (line in Coconut source)
    """
    (.:) :: Monad m => Text -> Form v m a -> Form v m a
    -- gives a part of a form a name; ~> is the same
    """  #139 (line in Coconut source)
    return _Ref(name, form)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ref)  #135 (line in Coconut source)


_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def _coconut_op_U7e_U3e(name: str, form: Form[_coconut_typevar_V_3, _coconut_typevar_A_3]) -> Form[_coconut_typevar_V_3, _coconut_typevar_A_3]:  #143 (line in Coconut source)
    """
    (.:) :: Monad m => Text -> Form v m a -> Form v m a
    -- gives a part of a form a name (an operator can't have a colon here)
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(ref)(name, form)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3e)  #143 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def popRef(form: Form) -> (_coconut.typing.Tuple[Maybe[str], Form]):  #151 (line in Coconut source)
        """
    popRef :: FormTree Identity v m a -> (Maybe Ref, FormTree Identity v m a)
    -- the topmost name in a form, if there's one, and the form without it
    """  #151 (line in Coconut source)

        if _coconut.isinstance(form, _Ref):  #157 (line in Coconut source)
            ref = form.ref  #157 (line in Coconut source)
            _coconut_case_form_8 = form.form  #157 (line in Coconut source)
            return (Just(ref), _coconut_case_form_8)  #157 (line in Coconut source)
        if _coconut.isinstance(form, _Map):  #158 (line in Coconut source)
            func = form.func  #158 (line in Coconut source)
            _coconut_case_form_9 = form.form  #158 (line in Coconut source)
            _coconut_where_name_0, _coconut_where_rest_0 = popRef(_coconut_case_form_9)  #160 (line in Coconut source)
            return (_coconut_where_name_0, _Map(func, _coconut_where_rest_0))  #159 (line in Coconut source)

        if _coconut.isinstance(form, _Metadata):  #161 (line in Coconut source)
            metadata = form.metadata  #161 (line in Coconut source)
            _coconut_case_form_10 = form.form  #161 (line in Coconut source)
            _coconut_where_name_1, _coconut_where_rest_1 = popRef(_coconut_case_form_10)  #163 (line in Coconut source)
            return (_coconut_where_name_1, _Metadata(metadata, _coconut_where_rest_1))  #162 (line in Coconut source)

        if _coconut.isinstance(form, _Missing):  #164 (line in Coconut source)
            message = form.message  #164 (line in Coconut source)
            return error(message)  #164 (line in Coconut source)
        return (nothing, form)  #165 (line in Coconut source)


else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('0 form', {"form": 'Form', "return": '(_coconut.typing.Tuple[Maybe[str], Form])'})  #151 (line in Coconut source)
    def popRef(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """
    popRef :: FormTree Identity v m a -> (Maybe Ref, FormTree Identity v m a)
    -- the topmost name in a form, if there's one, and the form without it
    """  #151 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_4:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Ref):  #157 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Ref and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, _Ref, '_Ref', 2)  #157 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_46[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_46[1]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_4 = True  #157 (line in Coconut source)
            if _coconut_match_check_4:  #157 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #157 (line in Coconut source)
                form = _coconut_match_set_name_form  #157 (line in Coconut source)

                return (Just(ref), form)  #157 (line in Coconut source)

        if not _coconut_match_check_4:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _Map):  #158 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _Map and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, _Map, '_Map', 2)  #158 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_48[0]  #158 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_48[1]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_4 = True  #158 (line in Coconut source)
            if _coconut_match_check_4:  #158 (line in Coconut source)
                func = _coconut_match_set_name_func  #158 (line in Coconut source)
                form = _coconut_match_set_name_form  #158 (line in Coconut source)

                _coconut_where_name_0, _coconut_where_rest_0 = popRef(form)  #160 (line in Coconut source)
                return (_coconut_where_name_0, _Map(func, _coconut_where_rest_0))  #159 (line in Coconut source)


        if not _coconut_match_check_4:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, _Metadata):  #161 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is _Metadata and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, _Metadata, '_Metadata', 2)  #161 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_metadata = _coconut_match_temp_50[0]  #161 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_50[1]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_4 = True  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                metadata = _coconut_match_set_name_metadata  #161 (line in Coconut source)
                form = _coconut_match_set_name_form  #161 (line in Coconut source)

                _coconut_where_name_1, _coconut_where_rest_1 = popRef(form)  #163 (line in Coconut source)
                return (_coconut_where_name_1, _Metadata(metadata, _coconut_where_rest_1))  #162 (line in Coconut source)


        if not _coconut_match_check_4:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, _Missing):  #164 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is _Missing and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, _Missing, '_Missing', 1)  #164 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_52[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_4 = True  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                message = _coconut_match_set_name_message  #164 (line in Coconut source)

                return _coconut_tail_call_of(error)(message)  #164 (line in Coconut source)

        if not _coconut_match_check_4:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #165 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_53  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_4 = True  #165 (line in Coconut source)
            if _coconut_match_check_4:  #165 (line in Coconut source)
                form = _coconut_match_set_name_form  #165 (line in Coconut source)

                return (nothing, form)  #165 (line in Coconut source)



        if _coconut_match_check_4 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def popRef', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




def getRef(form: Form) -> Maybe[str]:  #168 (line in Coconut source)
    """
    getRef :: FormTree Identity v m a -> Maybe Ref
    """  #171 (line in Coconut source)
    return popRef(form)[0]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRef)  #168 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def getMetadata(form: Form) -> T.List[Metadata]:  #175 (line in Coconut source)
        """
    getMetadata :: FormTree Identity v m a -> [Metadata]
    """  #175 (line in Coconut source)

        if _coconut.isinstance(form, _Map):  #180 (line in Coconut source)
            _coconut_case_form_11 = form.form  #180 (line in Coconut source)
            return getMetadata(_coconut_case_form_11)  #180 (line in Coconut source)
        if _coconut.isinstance(form, _Metadata):  #181 (line in Coconut source)
            metadata = form.metadata  #181 (line in Coconut source)
            _coconut_case_form_12 = form.form  #181 (line in Coconut source)
            return [*metadata, *getMetadata(_coconut_case_form_12)]  #181 (line in Coconut source)
        return []  #182 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('1 form', {"form": 'Form', "return": 'T.List[Metadata]'})  #175 (line in Coconut source)
    def getMetadata(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """
    getMetadata :: FormTree Identity v m a -> [Metadata]
    """  #175 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #175 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #175 (line in Coconut source)
        while True:  #175 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #175 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
            if not _coconut_match_check_5:  #180 (line in Coconut source)
                if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, _Map):  #180 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is _Map and _coconut.len(_coconut_match_temp_54) == 2 else _coconut_match_data_fields(_coconut_match_temp_54, _Map, '_Map', 2)  #180 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_form = _coconut_match_temp_55[1]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_5 = True  #180 (line in Coconut source)
                if _coconut_match_check_5:  #180 (line in Coconut source)
                    form = _coconut_match_set_name_form  #180 (line in Coconut source)

                    try:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = getMetadata is _coconut_recursive_func_1  #180 (line in Coconut source)
                    except _coconut.NameError:  #180 (line in Coconut source)
                        _coconut_tre_check_0 = False  #180 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #180 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(form)  #180 (line in Coconut source)
                        continue  #180 (line in Coconut source)
                    else:  #180 (line in Coconut source)
                        return _coconut_tail_call_of(getMetadata)(form)  #180 (line in Coconut source)


            if not _coconut_match_check_5:  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #181 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, _Metadata):  #181 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is _Metadata and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, _Metadata, '_Metadata', 2)  #181 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #181 (line in Coconut source)
                            _coconut_match_set_name_metadata = _coconut_match_temp_57[0]  #181 (line in Coconut source)
                            _coconut_match_set_name_form = _coconut_match_temp_57[1]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_5 = True  #181 (line in Coconut source)
                if _coconut_match_check_5:  #181 (line in Coconut source)
                    metadata = _coconut_match_set_name_metadata  #181 (line in Coconut source)
                    form = _coconut_match_set_name_form  #181 (line in Coconut source)

                    return [*metadata, *getMetadata(form)]  #181 (line in Coconut source)

            if not _coconut_match_check_5:  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_5 = True  #182 (line in Coconut source)
                if _coconut_match_check_5:  #182 (line in Coconut source)

                    return []  #182 (line in Coconut source)



            if _coconut_match_check_5 is False:  #175 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getMetadata', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)
            return None  #175 (line in Coconut source)

    _coconut_recursive_func_1 = getMetadata  #175 (line in Coconut source)



def lookupForm(path: Path, form: Form) -> T.List[Form]:  #185 (line in Coconut source)
    """
    lookupForm :: Path -> FormTree Identity v m a -> [SomeForm v m]
    -- the forms at a path
    """  #189 (line in Coconut source)
    return [found for found, _ in lookupFormMetadata(path, form)]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupForm)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def lookupFormMetadata(path: Path, form: Form) -> T.List[(_coconut.typing.Tuple[Form, T.List[Metadata]])]:  #193 (line in Coconut source)
    """
    lookupFormMetadata :: Path -> FormTree Identity v m a -> [(SomeForm v m, [Metadata])]
    -- with everything that's noted on the way there (and, unlike in Haskell,
    --  between the name and the form: ref("a", disable(text())) is disabled)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_look_up)([], path, form)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupFormMetadata)  #193 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _look_up(above: T.List[Metadata], path: Path, form: Form) -> T.List[(_coconut.typing.Tuple[Form, T.List[Metadata]])]:  #202 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #208 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) == 0:  #208 (line in Coconut source)
            return [(form, getMetadata(form) + above),]  #208 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((path,)))  #209 (line in Coconut source)
        if _coconut.isinstance(path, _coconut.abc.Sequence) and not _coconut.isinstance(path, (_coconut.str, _coconut.bytes)) and _coconut.len(path) >= 1:  #209 (line in Coconut source)
            name = path[0]  # pyright: ignore[reportGeneralTypeIssues]  #209 (line in Coconut source)
            rest = _coconut.tuple(path)[1:]  #209 (line in Coconut source)
            _coconut_case_path_0 = path  #209 (line in Coconut source)
            found, stripped = popRef(form)  #210 (line in Coconut source)
            noted = getMetadata(stripped) + above  #211 (line in Coconut source)
            if found == nothing:  #212 (line in Coconut source)
                return _look_up_in(noted, _coconut_case_path_0, stripped)  #213 (line in Coconut source)
            if found != Just(name):  #214 (line in Coconut source)
                return []  #215 (line in Coconut source)
            return _look_up_in(noted, rest, stripped) if rest else [(stripped, noted),]  #216 (line in Coconut source)


        raise _coconut.NotImplementedError  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('0 above, path, form', {"above": 'T.List[Metadata]', "path": 'Path', "form": 'Form', "return": 'T.List[(_coconut.typing.Tuple[Form, T.List[Metadata]])]'})  #202 (line in Coconut source)
    def _look_up(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_6:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("above" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #208 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #208 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 0):  #208 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_59  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_6 = True  #208 (line in Coconut source)
            if _coconut_match_check_6:  #208 (line in Coconut source)
                above = _coconut_match_set_name_above  #208 (line in Coconut source)
                form = _coconut_match_set_name_form  #208 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #208 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(above, (), form)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)

                return [(form, getMetadata(form) + above),]  #208 (line in Coconut source)

        if not _coconut_match_check_6:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("above" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("above")  #209 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("path")  #209 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #209 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_61, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_61) >= 1):  #209 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_match_temp_60  #209 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_61  #209 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_61[0]  #209 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_62  #209 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut.tuple(_coconut_match_temp_61)[1:]  #209 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_6 = True  #209 (line in Coconut source)
            if _coconut_match_check_6:  #209 (line in Coconut source)
                above = _coconut_match_set_name_above  #209 (line in Coconut source)
                path = _coconut_match_set_name_path  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #209 (line in Coconut source)
                form = _coconut_match_set_name_form  #209 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #209 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(above, (name,) + rest as path, form)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)

                found, stripped = popRef(form)  #210 (line in Coconut source)
                noted = getMetadata(stripped) + above  #211 (line in Coconut source)
                if found == nothing:  #212 (line in Coconut source)
                    return _coconut_tail_call_of(_look_up_in)(noted, path, stripped)  #213 (line in Coconut source)
                if found != Just(name):  #214 (line in Coconut source)
                    return []  #215 (line in Coconut source)
                if rest:  #216 (line in Coconut source)
                    return _coconut_tail_call_of(_look_up_in)(noted, rest, stripped)  #216 (line in Coconut source)
                return [(stripped, noted),]  #216 (line in Coconut source)



        if _coconut_match_check_6 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _look_up', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




def _look_up_in(  #219 (line in Coconut source)
    above: T.List[Metadata],  #220 (line in Coconut source)
    path: Path,  #221 (line in Coconut source)
    form: Form  #222 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Form, T.List[Metadata]])]:  #223 (line in Coconut source)
    return [found for child in children(form) for found in _look_up(above, path, child)]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look_up_in)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def lookupList(path: Path, form: Form) -> Form:  #227 (line in Coconut source)
    """
    lookupList :: Path -> FormTree Identity v m a -> SomeForm v m
    -- the list at a path
    """  #231 (line in Coconut source)
    _coconut_where_lists_0 = [found for x in lookupForm(path, form) for found in _lists(x)]  #237 (line in Coconut source)


    if _coconut_where_lists_0:  #235 (line in Coconut source)
        return _coconut_where_lists_0[0]  #235 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{fromPath(path)}: expected List, but got another form")  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupList)  #227 (line in Coconut source)


if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def _lists(form: Form) -> T.List[Form]:  #240 (line in Coconut source)

        if _coconut.isinstance(form, _Ap):  #242 (line in Coconut source)
            f = form.func  #242 (line in Coconut source)
            x = form.arg  #242 (line in Coconut source)
            return _lists(f) + _lists(x)  #242 (line in Coconut source)
        if (_coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Metadata)):  #243 (line in Coconut source)
            _coconut_case_form_13 = _coconut_sentinel  #243 (line in Coconut source)
            return _lists(_coconut_case_form_13)  #243 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #244 (line in Coconut source)
            _coconut_case_form_14 = form  #244 (line in Coconut source)
            return [_coconut_case_form_14,]  #244 (line in Coconut source)
        return []  #245 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 form', {"form": 'Form', "return": 'T.List[Form]'})  #240 (line in Coconut source)
    def _lists(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #240 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #240 (line in Coconut source)
        while True:  #240 (line in Coconut source)
            _coconut_match_check_7 = False  # type: _coconut.bool  #240 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
            if not _coconut_match_check_7:  #242 (line in Coconut source)
                if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #242 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, _Ap):  #242 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is _Ap and _coconut.len(_coconut_match_temp_64) == 2 else _coconut_match_data_fields(_coconut_match_temp_64, _Ap, '_Ap', 2)  #242 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #242 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_65[0]  #242 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_65[1]  #242 (line in Coconut source)
                            if not _coconut_match_kwargs:  #242 (line in Coconut source)
                                _coconut_match_check_7 = True  #242 (line in Coconut source)
                if _coconut_match_check_7:  #242 (line in Coconut source)
                    f = _coconut_match_set_name_f  #242 (line in Coconut source)
                    x = _coconut_match_set_name_x  #242 (line in Coconut source)

                    return _lists(f) + _lists(x)  #242 (line in Coconut source)

            if not _coconut_match_check_7:  #243 (line in Coconut source)
                if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_7 = True  #243 (line in Coconut source)
                if _coconut_match_check_7:  #243 (line in Coconut source)
                    _coconut_match_check_7 = False  #243 (line in Coconut source)
                    if not _coconut_match_check_7:  #243 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_66, _Map):  #243 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Map and _coconut.len(_coconut_match_temp_66) == 2 else _coconut_match_data_fields(_coconut_match_temp_66, _Map, '_Map', 2)  #243 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #243 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_67[1]  #243 (line in Coconut source)
                                _coconut_match_check_7 = True  #243 (line in Coconut source)
                        if _coconut_match_check_7:  #243 (line in Coconut source)
                            form = _coconut_match_set_name_form  #243 (line in Coconut source)

                    if not _coconut_match_check_7:  #243 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_66  #243 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_68, _Metadata):  #243 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is _Metadata and _coconut.len(_coconut_match_temp_68) == 2 else _coconut_match_data_fields(_coconut_match_temp_68, _Metadata, '_Metadata', 2)  #243 (line in Coconut source)
                            if _coconut_match_temp_69 is not None:  #243 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_69[1]  #243 (line in Coconut source)
                                _coconut_match_check_7 = True  #243 (line in Coconut source)
                        if _coconut_match_check_7:  #243 (line in Coconut source)
                            form = _coconut_match_set_name_form  #243 (line in Coconut source)

                if _coconut_match_check_7:  #243 (line in Coconut source)

                    try:  #243 (line in Coconut source)
                        _coconut_tre_check_0 = _lists is _coconut_recursive_func_2  #243 (line in Coconut source)
                    except _coconut.NameError:  #243 (line in Coconut source)
                        _coconut_tre_check_0 = False  #243 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #243 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(form)  #243 (line in Coconut source)
                        continue  #243 (line in Coconut source)
                    else:  #243 (line in Coconut source)
                        return _coconut_tail_call_of(_lists)(form)  #243 (line in Coconut source)


            if not _coconut_match_check_7:  #244 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #244 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, _List):  #244 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_70  #244 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is _List and _coconut.len(_coconut_match_temp_70) == 3 else _coconut_match_data_fields(_coconut_match_temp_70, _List, '_List', 3)  #244 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #244 (line in Coconut source)
                            if not _coconut_match_kwargs:  #244 (line in Coconut source)
                                _coconut_match_check_7 = True  #244 (line in Coconut source)
                if _coconut_match_check_7:  #244 (line in Coconut source)
                    form = _coconut_match_set_name_form  #244 (line in Coconut source)

                    return [form,]  #244 (line in Coconut source)

            if not _coconut_match_check_7:  #245 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #245 (line in Coconut source)
                if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_7 = True  #245 (line in Coconut source)
                if _coconut_match_check_7:  #245 (line in Coconut source)

                    return []  #245 (line in Coconut source)



            if _coconut_match_check_7 is False:  #240 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _lists', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)
            return None  #240 (line in Coconut source)

    _coconut_recursive_func_2 = _lists  #240 (line in Coconut source)



if TYPE_CHECKING:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def itemOf(form: Form, i: int) -> Form:  #248 (line in Coconut source)
        """The form of an item of a list, which starts out as the default that it has."""  #248 (line in Coconut source)

        if _coconut.isinstance(form, _List):  #251 (line in Coconut source)
            single = form.single  #251 (line in Coconut source)
            defaults = form.defaults  #252 (line in Coconut source)
            return (defaults[i] if 0 <= i < len(defaults) else single)  #252 (line in Coconut source)
        return error(f"expected List, but got {show(form)}")  #254 (line in Coconut source)


else:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    @_coconut_match_params('0 form, i', {"form": 'Form', "i": 'int', "return": 'Form'})  #248 (line in Coconut source)
    def itemOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
        """The form of an item of a list, which starts out as the default that it has."""  #248 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #248 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #248 (line in Coconut source)
        if not _coconut_match_check_8:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("i" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("i")  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, _List):  #251 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is _List and _coconut.len(_coconut_match_temp_72) == 3 else _coconut_match_data_fields(_coconut_match_temp_72, _List, '_List', 3)  #251 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_73  #251 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_single = _coconut_match_temp_74[0]  #251 (line in Coconut source)
                        _coconut_match_set_name_defaults = _coconut_match_temp_74[1]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_8 = True  #251 (line in Coconut source)
            if _coconut_match_check_8:  #251 (line in Coconut source)
                single = _coconut_match_set_name_single  #251 (line in Coconut source)
                defaults = _coconut_match_set_name_defaults  #251 (line in Coconut source)
                i = _coconut_match_set_name_i  #251 (line in Coconut source)

                return (defaults[i] if 0 <= i < len(defaults) else single)  #252 (line in Coconut source)

        if not _coconut_match_check_8:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("form" not in _coconut_match_kwargs):  #254 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_args[0]  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_8 = True  #254 (line in Coconut source)
            if _coconut_match_check_8:  #254 (line in Coconut source)
                form = _coconut_match_set_name_form  #254 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"expected List, but got {show(form)}")  #254 (line in Coconut source)



        if _coconut_match_check_8 is False:  #248 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def itemOf', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)




if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def toField(form: Form) -> Maybe[Field]:  #257 (line in Coconut source)
        """
    toField :: FormTree Identity v m a -> Maybe (SomeField v)
    -- a form's field, if it's only one
    """  #257 (line in Coconut source)

        if (_coconut.isinstance(form, _Ref) or _coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Metadata)):  #263 (line in Coconut source)
            _coconut_case_form_15 = _coconut_sentinel  #263 (line in Coconut source)
            return toField(_coconut_case_form_15)  #263 (line in Coconut source)
        if _coconut.isinstance(form, _Lone):  #264 (line in Coconut source)
            field = form.field  #264 (line in Coconut source)
            return Just(field)  #264 (line in Coconut source)
        return nothing  #265 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('1 form', {"form": 'Form', "return": 'Maybe[Field]'})  #257 (line in Coconut source)
    def toField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)
        """
    toField :: FormTree Identity v m a -> Maybe (SomeField v)
    -- a form's field, if it's only one
    """  #257 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #257 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #257 (line in Coconut source)
        while True:  #257 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #257 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
            if not _coconut_match_check_9:  #263 (line in Coconut source)
                if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0]  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_9 = True  #263 (line in Coconut source)
                if _coconut_match_check_9:  #263 (line in Coconut source)
                    _coconut_match_check_9 = False  #263 (line in Coconut source)
                    if not _coconut_match_check_9:  #263 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_75, _Ref):  #263 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is _Ref and _coconut.len(_coconut_match_temp_75) == 2 else _coconut_match_data_fields(_coconut_match_temp_75, _Ref, '_Ref', 2)  #263 (line in Coconut source)
                            if _coconut_match_temp_76 is not None:  #263 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_76[1]  #263 (line in Coconut source)
                                _coconut_match_check_9 = True  #263 (line in Coconut source)
                        if _coconut_match_check_9:  #263 (line in Coconut source)
                            form = _coconut_match_set_name_form  #263 (line in Coconut source)

                    if not _coconut_match_check_9:  #263 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_temp_75  #263 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_77, _Map):  #263 (line in Coconut source)
                            _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is _Map and _coconut.len(_coconut_match_temp_77) == 2 else _coconut_match_data_fields(_coconut_match_temp_77, _Map, '_Map', 2)  #263 (line in Coconut source)
                            if _coconut_match_temp_78 is not None:  #263 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_78[1]  #263 (line in Coconut source)
                                _coconut_match_check_9 = True  #263 (line in Coconut source)
                        if _coconut_match_check_9:  #263 (line in Coconut source)
                            form = _coconut_match_set_name_form  #263 (line in Coconut source)

                    if not _coconut_match_check_9:  #263 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_75  #263 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_79, _Metadata):  #263 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is _Metadata and _coconut.len(_coconut_match_temp_79) == 2 else _coconut_match_data_fields(_coconut_match_temp_79, _Metadata, '_Metadata', 2)  #263 (line in Coconut source)
                            if _coconut_match_temp_80 is not None:  #263 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_80[1]  #263 (line in Coconut source)
                                _coconut_match_check_9 = True  #263 (line in Coconut source)
                        if _coconut_match_check_9:  #263 (line in Coconut source)
                            form = _coconut_match_set_name_form  #263 (line in Coconut source)

                if _coconut_match_check_9:  #263 (line in Coconut source)

                    try:  #263 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_3  #263 (line in Coconut source)
                    except _coconut.NameError:  #263 (line in Coconut source)
                        _coconut_tre_check_0 = False  #263 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #263 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(form)  #263 (line in Coconut source)
                        continue  #263 (line in Coconut source)
                    else:  #263 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(form)  #263 (line in Coconut source)


            if not _coconut_match_check_9:  #264 (line in Coconut source)
                if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #264 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, _Lone):  #264 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is _Lone and _coconut.len(_coconut_match_temp_81) == 1 else _coconut_match_data_fields(_coconut_match_temp_81, _Lone, '_Lone', 1)  #264 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #264 (line in Coconut source)
                            _coconut_match_set_name_field = _coconut_match_temp_82[0]  #264 (line in Coconut source)
                            if not _coconut_match_kwargs:  #264 (line in Coconut source)
                                _coconut_match_check_9 = True  #264 (line in Coconut source)
                if _coconut_match_check_9:  #264 (line in Coconut source)
                    field = _coconut_match_set_name_field  #264 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(field)  #264 (line in Coconut source)

            if not _coconut_match_check_9:  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_9 = True  #265 (line in Coconut source)
                if _coconut_match_check_9:  #265 (line in Coconut source)

                    return nothing  #265 (line in Coconut source)



            if _coconut_match_check_9 is False:  #257 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toField', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)
            return None  #257 (line in Coconut source)

    _coconut_recursive_func_3 = toField  #257 (line in Coconut source)



@_coconut_tco  #268 (line in Coconut source)
def queryField(path: Path, form: Form) -> Field:  #268 (line in Coconut source)
    """
    queryField :: Path -> FormTree Identity v m a -> (forall b. Field v b -> c) -> c
    -- the field at a path (as an ordinary result)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_only_field)(fromPath(path), lookupForm(path, form))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryField)  #268 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _only_field(name: str, forms: _coconut.typing.Sequence[Form]) -> Field:  #276 (line in Coconut source)
    _coconut_where_found_0 = toField(forms[0]) if forms else nothing  #283 (line in Coconut source)


    if not forms:  #278 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"{name} does not exist")  #277 (line in Coconut source)
    if (isinstance)(_coconut_where_found_0, Just):  #280 (line in Coconut source)
        return _coconut_where_found_0.x  #279 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{name} is not a field")  #281 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_field)  #276 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def eval_(method: Method, env: Env, form: Form) -> T.Any:  #286 (line in Coconut source)
    """
    eval :: Monad m => Method -> Env m -> FormTree Identity v m a -> m (Result [(Path, v)] a, [(Path, FormInput)])
    -- a form's value, or its errors with where they are, and what was sent
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_eval)((), method, env, form)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval_)  #286 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def _eval(path: Path, method: Method, env: Env, form: Form) -> T.Any:  #294 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #294 (line in Coconut source)
            if _coconut.isinstance(form, _Ref) or _coconut.isinstance(form, _Lone) or _coconut.isinstance(form, _Ap) or _coconut.isinstance(form, _Map) or _coconut.isinstance(form, _List) or _coconut.isinstance(form, _Metadata) or _coconut.isinstance(form, _Effectful) or _coconut.isinstance(form, _Missing):  #294 (line in Coconut source)
                pass  #294 (line in Coconut source)
            else:  #294 (line in Coconut source)
                _coconut.match_must_be_total(form)  #294 (line in Coconut source)
        if _coconut.isinstance(form, _Ref):  #296 (line in Coconut source)
            ref = form.ref  #296 (line in Coconut source)
            _coconut_case_form_16 = form.form  #296 (line in Coconut source)
            return _eval((*path, ref), method, env, _coconut_case_form_16)  #296 (line in Coconut source)
        if _coconut.isinstance(form, _Lone):  #297 (line in Coconut source)
            field = form.field  #297 (line in Coconut source)
            return fmap(  #297 (line in Coconut source)
                lambda inputs: (  #298 (line in Coconut source)
                    Success(evalField(method, list(inputs), field)),  #299 (line in Coconut source)
                    [(path, sent) for sent in inputs]),  #300 (line in Coconut source)
                env(path))  #302 (line in Coconut source)
        if _coconut.isinstance(form, _Ap):  #304 (line in Coconut source)
            f = form.func  #304 (line in Coconut source)
            x = form.arg  #304 (line in Coconut source)
            return liftA2(  #304 (line in Coconut source)
                _applied, _eval(path, method, env, f), _eval(path, method, env, x))  #305 (line in Coconut source)
        if _coconut.isinstance(form, _Map):  #307 (line in Coconut source)
            func = form.func  #307 (line in Coconut source)
            _coconut_case_form_17 = form.form  #307 (line in Coconut source)
            return (bind)(_eval(path, method, env, _coconut_case_form_17), _coconut_partial(_mapped, path, func))  #308 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #309 (line in Coconut source)
            indices = form.indices  #309 (line in Coconut source)
            _coconut_case_form_18 = form  #309 (line in Coconut source)
            return (bind)(_eval(path, method, env, indices), _coconut_partial(_items, path, method, env, _coconut_case_form_18))  #310 (line in Coconut source)
        if _coconut.isinstance(form, _Metadata):  #311 (line in Coconut source)
            _coconut_case_form_19 = form.form  #311 (line in Coconut source)
            return _eval(path, method, env, _coconut_case_form_19)  #311 (line in Coconut source)
        if _coconut.isinstance(form, _Effectful):  #312 (line in Coconut source)
            m = form.make  #312 (line in Coconut source)
            return (bind)(m, _coconut_partial(_eval, path, method, env))  #313 (line in Coconut source)
        if _coconut.isinstance(form, _Missing):  #314 (line in Coconut source)
            message = form.message  #314 (line in Coconut source)
            return error(message)  #314 (line in Coconut source)


        raise _coconut.NotImplementedError  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('0 path, method, env, form', {"path": 'Path', "method": 'Method', "env": 'Env', "form": 'Form', "return": 'T.Any'})  #294 (line in Coconut source)
    def _eval(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)

        def _coconut_mock_4(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #294 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #294 (line in Coconut source)
        while True:  #294 (line in Coconut source)
            _coconut_match_check_10 = False  # type: _coconut.bool  #294 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #294 (line in Coconut source)
            if not _coconut_match_check_10:  #296 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("method" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #296 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #296 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[1]  #296 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[2]  #296 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[3]  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_83, _Ref):  #296 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_temp_83 if _coconut_type(_coconut_match_temp_83) is _Ref and _coconut.len(_coconut_match_temp_83) == 2 else _coconut_match_data_fields(_coconut_match_temp_83, _Ref, '_Ref', 2)  #296 (line in Coconut source)
                        if _coconut_match_temp_84 is not None:  #296 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_84[0]  #296 (line in Coconut source)
                            _coconut_match_set_name_form = _coconut_match_temp_84[1]  #296 (line in Coconut source)
                            if not _coconut_match_kwargs:  #296 (line in Coconut source)
                                _coconut_match_check_10 = True  #296 (line in Coconut source)
                if _coconut_match_check_10:  #296 (line in Coconut source)
                    path = _coconut_match_set_name_path  #296 (line in Coconut source)
                    method = _coconut_match_set_name_method  #296 (line in Coconut source)
                    env = _coconut_match_set_name_env  #296 (line in Coconut source)
                    ref = _coconut_match_set_name_ref  #296 (line in Coconut source)
                    form = _coconut_match_set_name_form  #296 (line in Coconut source)

                    try:  #296 (line in Coconut source)
                        _coconut_tre_check_0 = _eval is _coconut_recursive_func_4  #296 (line in Coconut source)
                    except _coconut.NameError:  #296 (line in Coconut source)
                        _coconut_tre_check_0 = False  #296 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #296 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_4((*path, ref), method, env, form)  #296 (line in Coconut source)
                        continue  #296 (line in Coconut source)
                    else:  #296 (line in Coconut source)
                        return _coconut_tail_call_of(_eval)((*path, ref), method, env, form)  #296 (line in Coconut source)


            if not _coconut_match_check_10:  #297 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("method" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #297 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #297 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[1]  #297 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[2]  #297 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3]  #297 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_85, _Lone):  #297 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is _Lone and _coconut.len(_coconut_match_temp_85) == 1 else _coconut_match_data_fields(_coconut_match_temp_85, _Lone, '_Lone', 1)  #297 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #297 (line in Coconut source)
                            _coconut_match_set_name_field = _coconut_match_temp_86[0]  #297 (line in Coconut source)
                            if not _coconut_match_kwargs:  #297 (line in Coconut source)
                                _coconut_match_check_10 = True  #297 (line in Coconut source)
                if _coconut_match_check_10:  #297 (line in Coconut source)
                    path = _coconut_match_set_name_path  #297 (line in Coconut source)
                    method = _coconut_match_set_name_method  #297 (line in Coconut source)
                    env = _coconut_match_set_name_env  #297 (line in Coconut source)
                    field = _coconut_match_set_name_field  #297 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(  #297 (line in Coconut source)
                        lambda inputs: (  #298 (line in Coconut source)
                            Success(evalField(method, list(inputs), field)),  #299 (line in Coconut source)
                            [(path, sent) for sent in inputs]),  #300 (line in Coconut source)
                        env(path))  #302 (line in Coconut source)

            if not _coconut_match_check_10:  #304 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("method" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #304 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #304 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[1]  #304 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[2]  #304 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3]  #304 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_87, _Ap):  #304 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is _Ap and _coconut.len(_coconut_match_temp_87) == 2 else _coconut_match_data_fields(_coconut_match_temp_87, _Ap, '_Ap', 2)  #304 (line in Coconut source)
                        if _coconut_match_temp_88 is not None:  #304 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_88[0]  #304 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_88[1]  #304 (line in Coconut source)
                            if not _coconut_match_kwargs:  #304 (line in Coconut source)
                                _coconut_match_check_10 = True  #304 (line in Coconut source)
                if _coconut_match_check_10:  #304 (line in Coconut source)
                    path = _coconut_match_set_name_path  #304 (line in Coconut source)
                    method = _coconut_match_set_name_method  #304 (line in Coconut source)
                    env = _coconut_match_set_name_env  #304 (line in Coconut source)
                    f = _coconut_match_set_name_f  #304 (line in Coconut source)
                    x = _coconut_match_set_name_x  #304 (line in Coconut source)

                    return _coconut_tail_call_of(liftA2)(  #304 (line in Coconut source)
                        _applied, _eval(path, method, env, f), _eval(path, method, env, x))  #305 (line in Coconut source)

            if not _coconut_match_check_10:  #307 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("method" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #307 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[1]  #307 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[2]  #307 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, _Map):  #307 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is _Map and _coconut.len(_coconut_match_temp_89) == 2 else _coconut_match_data_fields(_coconut_match_temp_89, _Map, '_Map', 2)  #307 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #307 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_90[0]  #307 (line in Coconut source)
                            _coconut_match_set_name_form = _coconut_match_temp_90[1]  #307 (line in Coconut source)
                            if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                _coconut_match_check_10 = True  #307 (line in Coconut source)
                if _coconut_match_check_10:  #307 (line in Coconut source)
                    path = _coconut_match_set_name_path  #307 (line in Coconut source)
                    method = _coconut_match_set_name_method  #307 (line in Coconut source)
                    env = _coconut_match_set_name_env  #307 (line in Coconut source)
                    func = _coconut_match_set_name_func  #307 (line in Coconut source)
                    form = _coconut_match_set_name_form  #307 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(_eval(path, method, env, form), _coconut_partial(_mapped, path, func))  #308 (line in Coconut source)

            if not _coconut_match_check_10:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("method" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("form" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #309 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("method")  #309 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("env")  #309 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("form")  #309 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_94, _List):  #309 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_91  #309 (line in Coconut source)
                        _coconut_match_set_name_method = _coconut_match_temp_92  #309 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_93  #309 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_94  #309 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is _List and _coconut.len(_coconut_match_temp_94) == 3 else _coconut_match_data_fields(_coconut_match_temp_94, _List, '_List', 3)  #309 (line in Coconut source)
                        if _coconut_match_temp_95 is not None:  #309 (line in Coconut source)
                            _coconut_match_set_name_indices = _coconut_match_temp_95[2]  #309 (line in Coconut source)
                            if not _coconut_match_kwargs:  #309 (line in Coconut source)
                                _coconut_match_check_10 = True  #309 (line in Coconut source)
                if _coconut_match_check_10:  #309 (line in Coconut source)
                    path = _coconut_match_set_name_path  #309 (line in Coconut source)
                    method = _coconut_match_set_name_method  #309 (line in Coconut source)
                    env = _coconut_match_set_name_env  #309 (line in Coconut source)
                    form = _coconut_match_set_name_form  #309 (line in Coconut source)
                    indices = _coconut_match_set_name_indices  #309 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(_eval(path, method, env, indices), _coconut_partial(_items, path, method, env, form))  #310 (line in Coconut source)

            if not _coconut_match_check_10:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("method" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #311 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[1]  #311 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[2]  #311 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[3]  #311 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_96, _Metadata):  #311 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is _Metadata and _coconut.len(_coconut_match_temp_96) == 2 else _coconut_match_data_fields(_coconut_match_temp_96, _Metadata, '_Metadata', 2)  #311 (line in Coconut source)
                        if _coconut_match_temp_97 is not None:  #311 (line in Coconut source)
                            _coconut_match_set_name_form = _coconut_match_temp_97[1]  #311 (line in Coconut source)
                            if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                _coconut_match_check_10 = True  #311 (line in Coconut source)
                if _coconut_match_check_10:  #311 (line in Coconut source)
                    path = _coconut_match_set_name_path  #311 (line in Coconut source)
                    method = _coconut_match_set_name_method  #311 (line in Coconut source)
                    env = _coconut_match_set_name_env  #311 (line in Coconut source)
                    form = _coconut_match_set_name_form  #311 (line in Coconut source)

                    return _coconut_tail_call_of(_eval)(path, method, env, form)  #311 (line in Coconut source)

            if not _coconut_match_check_10:  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("method" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #312 (line in Coconut source)
                    _coconut_match_set_name_method = _coconut_match_args[1]  #312 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[2]  #312 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[3]  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_98, _Effectful):  #312 (line in Coconut source)
                        _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is _Effectful and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, _Effectful, '_Effectful', 1)  #312 (line in Coconut source)
                        if _coconut_match_temp_99 is not None:  #312 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_99[0]  #312 (line in Coconut source)
                            if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                _coconut_match_check_10 = True  #312 (line in Coconut source)
                if _coconut_match_check_10:  #312 (line in Coconut source)
                    path = _coconut_match_set_name_path  #312 (line in Coconut source)
                    method = _coconut_match_set_name_method  #312 (line in Coconut source)
                    env = _coconut_match_set_name_env  #312 (line in Coconut source)
                    m = _coconut_match_set_name_m  #312 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(m, _coconut_partial(_eval, path, method, env))  #313 (line in Coconut source)

            if not _coconut_match_check_10:  #314 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
                if _coconut_match_args_len == 4:  #314 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[3]  #314 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_100, _Missing):  #314 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100 if _coconut_type(_coconut_match_temp_100) is _Missing and _coconut.len(_coconut_match_temp_100) == 1 else _coconut_match_data_fields(_coconut_match_temp_100, _Missing, '_Missing', 1)  #314 (line in Coconut source)
                        if _coconut_match_temp_101 is not None:  #314 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_101[0]  #314 (line in Coconut source)
                            if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                _coconut_match_check_10 = True  #314 (line in Coconut source)
                if _coconut_match_check_10:  #314 (line in Coconut source)
                    message = _coconut_match_set_name_message  #314 (line in Coconut source)

                    return _coconut_tail_call_of(error)(message)  #314 (line in Coconut source)



            if _coconut_match_check_10 is False:  #294 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _eval', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)
            return None  #294 (line in Coconut source)

    _coconut_recursive_func_4 = _eval  #294 (line in Coconut source)



if TYPE_CHECKING:  #317 (line in Coconut source)
    _Evaluated = _coconut.TypeAliasType("_Evaluated", '(_coconut.typing.Tuple[Result[T.List[(_coconut.typing.Tuple[Path, T.Any])], T.Any], Inputs])')  # type: _coconut.typing.TypeAlias  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    _Evaluated = _coconut_type_alias('_Evaluated', '(_coconut.typing.Tuple[Result[T.List[(_coconut.typing.Tuple[Path, T.Any])], T.Any], Inputs])', _coconut.globals())  #317 (line in Coconut source)



def _applied(f: _Evaluated, x: _Evaluated) -> _Evaluated:  #320 (line in Coconut source)
    return (f[0].__ap__(x[0]), f[1] + x[1])  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #320 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _mapped(path: Path, func: _coconut.typing.Callable[[T.Any], T.Any], evaluated: _Evaluated) -> T.Any:  #324 (line in Coconut source)
    if (isinstance)(evaluated[0], Success):  #328 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #325 (line in Coconut source)
            lambda r: (resultMapError(lambda err: [(path, err),], r), evaluated[1]),  #326 (line in Coconut source)
            func(evaluated[0].x))  #327 (line in Coconut source)
    return _coconut_tail_call_of(pure)(evaluated)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _items(  #331 (line in Coconut source)
    path: Path,  #332 (line in Coconut source)
    method: Method,  #333 (line in Coconut source)
    env: Env,  #334 (line in Coconut source)
    form: Form,  #335 (line in Coconut source)
    evaluated: _Evaluated  #336 (line in Coconut source)
    ) -> T.Any:  #337 (line in Coconut source)
    if (isinstance)(evaluated[0], Success):  #344 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(  #338 (line in Coconut source)
            _collected, evaluated[1]),  #339 (line in Coconut source)
            mapM(  #340 (line in Coconut source)
                lambda i: _eval((*path, str(i)), method, env, itemOf(form, i)),  #341 (line in Coconut source)
                list(evaluated[0].x)))  #342 (line in Coconut source)
    return _coconut_tail_call_of(pure)(evaluated)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #331 (line in Coconut source)


def _collected(inputs: Inputs, found: _coconut.typing.Sequence[_Evaluated]) -> _Evaluated:  #347 (line in Coconut source)
    _coconut_where_errs_0 = [err for r, _ in found if (isinstance)(r, Error) for err in r.error]  #353 (line in Coconut source)
    _coconut_where_all_inputs_0 = inputs + [sent for _, more in found for sent in more]  #354 (line in Coconut source)


    return (Error(_coconut_where_errs_0) if _coconut_where_errs_0 else Success(  #348 (line in Coconut source)
            [r.x for r, _ in found if (isinstance)(r, Success)]), _coconut_where_all_inputs_0)  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #347 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    def formMapView(func: _coconut.typing.Callable[[T.Any], T.Any], form: Form) -> Form:  #357 (line in Coconut source)
        """
    formMapView :: Monad m => (v -> w) -> FormTree Identity v m a -> FormTree Identity w m a
    """  #357 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #357 (line in Coconut source)
            if _coconut.isinstance(form, _Ref) or _coconut.isinstance(form, _Lone) or _coconut.isinstance(form, _Ap) or _coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Effectful) or _coconut.isinstance(form, _List) or _coconut.isinstance(form, _Metadata) or _coconut.isinstance(form, _Missing):  #357 (line in Coconut source)
                pass  #357 (line in Coconut source)
            else:  #357 (line in Coconut source)
                _coconut.match_must_be_total(form)  #357 (line in Coconut source)
        if _coconut.isinstance(form, _Ref):  #362 (line in Coconut source)
            ref = form.ref  #362 (line in Coconut source)
            _coconut_case_form_20 = form.form  #362 (line in Coconut source)
            return _Ref(ref, formMapView(func, _coconut_case_form_20))  #362 (line in Coconut source)
        if _coconut.isinstance(form, _Lone):  #363 (line in Coconut source)
            field = form.field  #363 (line in Coconut source)
            return _Lone(fieldMapView(func, field))  #363 (line in Coconut source)
        if _coconut.isinstance(form, _Ap):  #364 (line in Coconut source)
            f = form.func  #364 (line in Coconut source)
            _coconut_case_x_0 = form.arg  #364 (line in Coconut source)
            return _Ap(formMapView(func, f), formMapView(func, _coconut_case_x_0))  #364 (line in Coconut source)
        if _coconut.isinstance(form, _Map):  #365 (line in Coconut source)
            g = form.func  #365 (line in Coconut source)
            _coconut_case_form_21 = form.form  #365 (line in Coconut source)
            return _Map(_coconut_base_compose(g,  #365 (line in Coconut source)
                (_coconut_partial(fmap, _coconut_partial(resultMapError, func)), 0, False)), formMapView(func, _coconut_case_form_21))  #366 (line in Coconut source)
        if _coconut.isinstance(form, _Effectful):  #368 (line in Coconut source)
            m = form.make  #368 (line in Coconut source)
            return _Effectful(fmap(_coconut_partial(formMapView, func), m))  #368 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #369 (line in Coconut source)
            single = form.single  #369 (line in Coconut source)
            defaults = form.defaults  #369 (line in Coconut source)
            indices = form.indices  #369 (line in Coconut source)
            return _List(  #369 (line in Coconut source)
                formMapView(func, single),  #370 (line in Coconut source)
                [formMapView(func, x) for x in defaults],  #371 (line in Coconut source)
                formMapView(func, indices))  #372 (line in Coconut source)
        if _coconut.isinstance(form, _Metadata):  #374 (line in Coconut source)
            metadata = form.metadata  #374 (line in Coconut source)
            _coconut_case_form_22 = form.form  #374 (line in Coconut source)
            return _Metadata(metadata, formMapView(func, _coconut_case_form_22))  #374 (line in Coconut source)
        if _coconut.isinstance(form, _Missing):  #375 (line in Coconut source)
            _coconut_case_form_23 = form  #375 (line in Coconut source)
            return _coconut_case_form_23  #375 (line in Coconut source)


        raise _coconut.NotImplementedError  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_match_params('0 func, form', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "form": 'Form', "return": 'Form'})  #357 (line in Coconut source)
    def formMapView(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """
    formMapView :: Monad m => (v -> w) -> FormTree Identity v m a -> FormTree Identity w m a
    """  #357 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        if not _coconut_match_check_11:  #362 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1]  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, _Ref):  #362 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_temp_102 if _coconut_type(_coconut_match_temp_102) is _Ref and _coconut.len(_coconut_match_temp_102) == 2 else _coconut_match_data_fields(_coconut_match_temp_102, _Ref, '_Ref', 2)  #362 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_103[0]  #362 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_103[1]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_11 = True  #362 (line in Coconut source)
            if _coconut_match_check_11:  #362 (line in Coconut source)
                func = _coconut_match_set_name_func  #362 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #362 (line in Coconut source)
                form = _coconut_match_set_name_form  #362 (line in Coconut source)

                return _Ref(ref, formMapView(func, form))  #362 (line in Coconut source)

        if not _coconut_match_check_11:  #363 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, _Lone):  #363 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is _Lone and _coconut.len(_coconut_match_temp_104) == 1 else _coconut_match_data_fields(_coconut_match_temp_104, _Lone, '_Lone', 1)  #363 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #363 (line in Coconut source)
                        _coconut_match_set_name_field = _coconut_match_temp_105[0]  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_11 = True  #363 (line in Coconut source)
            if _coconut_match_check_11:  #363 (line in Coconut source)
                func = _coconut_match_set_name_func  #363 (line in Coconut source)
                field = _coconut_match_set_name_field  #363 (line in Coconut source)

                return _Lone(fieldMapView(func, field))  #363 (line in Coconut source)

        if not _coconut_match_check_11:  #364 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #364 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #364 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1]  #364 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_106, _Ap):  #364 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_temp_106 if _coconut_type(_coconut_match_temp_106) is _Ap and _coconut.len(_coconut_match_temp_106) == 2 else _coconut_match_data_fields(_coconut_match_temp_106, _Ap, '_Ap', 2)  #364 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #364 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_107[0]  #364 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_107[1]  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_11 = True  #364 (line in Coconut source)
            if _coconut_match_check_11:  #364 (line in Coconut source)
                func = _coconut_match_set_name_func  #364 (line in Coconut source)
                f = _coconut_match_set_name_f  #364 (line in Coconut source)
                x = _coconut_match_set_name_x  #364 (line in Coconut source)

                return _Ap(formMapView(func, f), formMapView(func, x))  #364 (line in Coconut source)

        if not _coconut_match_check_11:  #365 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #365 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, _Map):  #365 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is _Map and _coconut.len(_coconut_match_temp_108) == 2 else _coconut_match_data_fields(_coconut_match_temp_108, _Map, '_Map', 2)  #365 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #365 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_109[0]  #365 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_109[1]  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_11 = True  #365 (line in Coconut source)
            if _coconut_match_check_11:  #365 (line in Coconut source)
                func = _coconut_match_set_name_func  #365 (line in Coconut source)
                g = _coconut_match_set_name_g  #365 (line in Coconut source)
                form = _coconut_match_set_name_form  #365 (line in Coconut source)

                return _Map(_coconut_base_compose(g,  #365 (line in Coconut source)
                    (_coconut_partial(fmap, _coconut_partial(resultMapError, func)), 0, False)), formMapView(func, form))  #366 (line in Coconut source)

        if not _coconut_match_check_11:  #368 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #368 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #368 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, _Effectful):  #368 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_temp_110 if _coconut_type(_coconut_match_temp_110) is _Effectful and _coconut.len(_coconut_match_temp_110) == 1 else _coconut_match_data_fields(_coconut_match_temp_110, _Effectful, '_Effectful', 1)  #368 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_111[0]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_11 = True  #368 (line in Coconut source)
            if _coconut_match_check_11:  #368 (line in Coconut source)
                func = _coconut_match_set_name_func  #368 (line in Coconut source)
                m = _coconut_match_set_name_m  #368 (line in Coconut source)

                return _Effectful(fmap(_coconut_partial(formMapView, func), m))  #368 (line in Coconut source)

        if not _coconut_match_check_11:  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, _List):  #369 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_temp_112 if _coconut_type(_coconut_match_temp_112) is _List and _coconut.len(_coconut_match_temp_112) == 3 else _coconut_match_data_fields(_coconut_match_temp_112, _List, '_List', 3)  #369 (line in Coconut source)
                    if _coconut_match_temp_113 is not None:  #369 (line in Coconut source)
                        _coconut_match_set_name_single = _coconut_match_temp_113[0]  #369 (line in Coconut source)
                        _coconut_match_set_name_defaults = _coconut_match_temp_113[1]  #369 (line in Coconut source)
                        _coconut_match_set_name_indices = _coconut_match_temp_113[2]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_11 = True  #369 (line in Coconut source)
            if _coconut_match_check_11:  #369 (line in Coconut source)
                func = _coconut_match_set_name_func  #369 (line in Coconut source)
                single = _coconut_match_set_name_single  #369 (line in Coconut source)
                defaults = _coconut_match_set_name_defaults  #369 (line in Coconut source)
                indices = _coconut_match_set_name_indices  #369 (line in Coconut source)

                return _List(  #369 (line in Coconut source)
                    formMapView(func, single),  #370 (line in Coconut source)
                    [formMapView(func, x) for x in defaults],  #371 (line in Coconut source)
                    formMapView(func, indices))  #372 (line in Coconut source)

        if not _coconut_match_check_11:  #374 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #374 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #374 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[1]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_114, _Metadata):  #374 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_temp_114 if _coconut_type(_coconut_match_temp_114) is _Metadata and _coconut.len(_coconut_match_temp_114) == 2 else _coconut_match_data_fields(_coconut_match_temp_114, _Metadata, '_Metadata', 2)  #374 (line in Coconut source)
                    if _coconut_match_temp_115 is not None:  #374 (line in Coconut source)
                        _coconut_match_set_name_metadata = _coconut_match_temp_115[0]  #374 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_115[1]  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_11 = True  #374 (line in Coconut source)
            if _coconut_match_check_11:  #374 (line in Coconut source)
                func = _coconut_match_set_name_func  #374 (line in Coconut source)
                metadata = _coconut_match_set_name_metadata  #374 (line in Coconut source)
                form = _coconut_match_set_name_form  #374 (line in Coconut source)

                return _Metadata(metadata, formMapView(func, form))  #374 (line in Coconut source)

        if not _coconut_match_check_11:  #375 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("form" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("form")  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, _Missing):  #375 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_116  #375 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is _Missing and _coconut.len(_coconut_match_temp_116) == 1 else _coconut_match_data_fields(_coconut_match_temp_116, _Missing, '_Missing', 1)  #375 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_11 = True  #375 (line in Coconut source)
            if _coconut_match_check_11:  #375 (line in Coconut source)
                form = _coconut_match_set_name_form  #375 (line in Coconut source)

                return form  #375 (line in Coconut source)



        if _coconut_match_check_11 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def formMapView', _coconut_match_args, _coconut_match_kwargs)  #357 (line in Coconut source)




if TYPE_CHECKING:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    def debugFormPaths(form: Form) -> T.List[Path]:  #378 (line in Coconut source)
        """
    debugFormPaths :: (Monad m, Monoid v) => FormTree Identity v m a -> [Path]
    """  #378 (line in Coconut source)

        if _coconut.isinstance(form, _Ref):  #383 (line in Coconut source)
            ref = form.ref  #383 (line in Coconut source)
            _coconut_case_form_24 = form.form  #383 (line in Coconut source)
            return [(ref, *path) for path in debugFormPaths(_coconut_case_form_24)]  #383 (line in Coconut source)
        if _coconut.isinstance(form, _Ap):  #384 (line in Coconut source)
            f = form.func  #384 (line in Coconut source)
            x = form.arg  #384 (line in Coconut source)
            return debugFormPaths(f) + debugFormPaths(x)  #384 (line in Coconut source)
        if (_coconut.isinstance(form, _Map) or _coconut.isinstance(form, _Metadata)):  #385 (line in Coconut source)
            _coconut_case_form_25 = _coconut_sentinel  #385 (line in Coconut source)
            return debugFormPaths(_coconut_case_form_25)  #385 (line in Coconut source)
        if _coconut.isinstance(form, _List):  #386 (line in Coconut source)
            indices = form.indices  #386 (line in Coconut source)
            _coconut_case_form_26 = form  #386 (line in Coconut source)
            return debugFormPaths(indices) + [  #387 (line in Coconut source)
                ("0", *path) for path in debugFormPaths(itemOf(_coconut_case_form_26, 0))]  #388 (line in Coconut source)
        return [(),]  #390 (line in Coconut source)


else:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    @_coconut_match_params('0 form', {"form": 'Form', "return": 'T.List[Path]'})  #378 (line in Coconut source)
    def debugFormPaths(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)
        """
    debugFormPaths :: (Monad m, Monoid v) => FormTree Identity v m a -> [Path]
    """  #378 (line in Coconut source)
        def _coconut_mock_5(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #378 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #378 (line in Coconut source)
        while True:  #378 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #378 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #378 (line in Coconut source)
            if not _coconut_match_check_12:  #383 (line in Coconut source)
                if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0]  #383 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_118, _Ref):  #383 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_temp_118 if _coconut_type(_coconut_match_temp_118) is _Ref and _coconut.len(_coconut_match_temp_118) == 2 else _coconut_match_data_fields(_coconut_match_temp_118, _Ref, '_Ref', 2)  #383 (line in Coconut source)
                        if _coconut_match_temp_119 is not None:  #383 (line in Coconut source)
                            _coconut_match_set_name_ref = _coconut_match_temp_119[0]  #383 (line in Coconut source)
                            _coconut_match_set_name_form = _coconut_match_temp_119[1]  #383 (line in Coconut source)
                            if not _coconut_match_kwargs:  #383 (line in Coconut source)
                                _coconut_match_check_12 = True  #383 (line in Coconut source)
                if _coconut_match_check_12:  #383 (line in Coconut source)
                    ref = _coconut_match_set_name_ref  #383 (line in Coconut source)
                    form = _coconut_match_set_name_form  #383 (line in Coconut source)

                    return [(ref, *path) for path in debugFormPaths(form)]  #383 (line in Coconut source)

            if not _coconut_match_check_12:  #384 (line in Coconut source)
                if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[0]  #384 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_120, _Ap):  #384 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_temp_120 if _coconut_type(_coconut_match_temp_120) is _Ap and _coconut.len(_coconut_match_temp_120) == 2 else _coconut_match_data_fields(_coconut_match_temp_120, _Ap, '_Ap', 2)  #384 (line in Coconut source)
                        if _coconut_match_temp_121 is not None:  #384 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_121[0]  #384 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_121[1]  #384 (line in Coconut source)
                            if not _coconut_match_kwargs:  #384 (line in Coconut source)
                                _coconut_match_check_12 = True  #384 (line in Coconut source)
                if _coconut_match_check_12:  #384 (line in Coconut source)
                    f = _coconut_match_set_name_f  #384 (line in Coconut source)
                    x = _coconut_match_set_name_x  #384 (line in Coconut source)

                    return debugFormPaths(f) + debugFormPaths(x)  #384 (line in Coconut source)

            if not _coconut_match_check_12:  #385 (line in Coconut source)
                if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[0]  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_12 = True  #385 (line in Coconut source)
                if _coconut_match_check_12:  #385 (line in Coconut source)
                    _coconut_match_check_12 = False  #385 (line in Coconut source)
                    if not _coconut_match_check_12:  #385 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_122, _Map):  #385 (line in Coconut source)
                            _coconut_match_temp_123 = _coconut_match_temp_122 if _coconut_type(_coconut_match_temp_122) is _Map and _coconut.len(_coconut_match_temp_122) == 2 else _coconut_match_data_fields(_coconut_match_temp_122, _Map, '_Map', 2)  #385 (line in Coconut source)
                            if _coconut_match_temp_123 is not None:  #385 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_123[1]  #385 (line in Coconut source)
                                _coconut_match_check_12 = True  #385 (line in Coconut source)
                        if _coconut_match_check_12:  #385 (line in Coconut source)
                            form = _coconut_match_set_name_form  #385 (line in Coconut source)

                    if not _coconut_match_check_12:  #385 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_match_temp_122  #385 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_124, _Metadata):  #385 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is _Metadata and _coconut.len(_coconut_match_temp_124) == 2 else _coconut_match_data_fields(_coconut_match_temp_124, _Metadata, '_Metadata', 2)  #385 (line in Coconut source)
                            if _coconut_match_temp_125 is not None:  #385 (line in Coconut source)
                                _coconut_match_set_name_form = _coconut_match_temp_125[1]  #385 (line in Coconut source)
                                _coconut_match_check_12 = True  #385 (line in Coconut source)
                        if _coconut_match_check_12:  #385 (line in Coconut source)
                            form = _coconut_match_set_name_form  #385 (line in Coconut source)

                if _coconut_match_check_12:  #385 (line in Coconut source)

                    try:  #385 (line in Coconut source)
                        _coconut_tre_check_0 = debugFormPaths is _coconut_recursive_func_5  #385 (line in Coconut source)
                    except _coconut.NameError:  #385 (line in Coconut source)
                        _coconut_tre_check_0 = False  #385 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #385 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_5(form)  #385 (line in Coconut source)
                        continue  #385 (line in Coconut source)
                    else:  #385 (line in Coconut source)
                        return _coconut_tail_call_of(debugFormPaths)(form)  #385 (line in Coconut source)


            if not _coconut_match_check_12:  #386 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #386 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_126, _List):  #386 (line in Coconut source)
                        _coconut_match_set_name_form = _coconut_match_temp_126  #386 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_match_temp_126 if _coconut_type(_coconut_match_temp_126) is _List and _coconut.len(_coconut_match_temp_126) == 3 else _coconut_match_data_fields(_coconut_match_temp_126, _List, '_List', 3)  #386 (line in Coconut source)
                        if _coconut_match_temp_127 is not None:  #386 (line in Coconut source)
                            _coconut_match_set_name_indices = _coconut_match_temp_127[2]  #386 (line in Coconut source)
                            if not _coconut_match_kwargs:  #386 (line in Coconut source)
                                _coconut_match_check_12 = True  #386 (line in Coconut source)
                if _coconut_match_check_12:  #386 (line in Coconut source)
                    form = _coconut_match_set_name_form  #386 (line in Coconut source)
                    indices = _coconut_match_set_name_indices  #386 (line in Coconut source)

                    return debugFormPaths(indices) + [  #387 (line in Coconut source)
                        ("0", *path) for path in debugFormPaths(itemOf(form, 0))]  #388 (line in Coconut source)

            if not _coconut_match_check_12:  #390 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #390 (line in Coconut source)
                if _coconut_match_args_len == 1:  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_12 = True  #390 (line in Coconut source)
                if _coconut_match_check_12:  #390 (line in Coconut source)

                    return [(),]  #390 (line in Coconut source)



            if _coconut_match_check_12 is False:  #378 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def debugFormPaths', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)
            return None  #378 (line in Coconut source)

    _coconut_recursive_func_5 = debugFormPaths  #378 (line in Coconut source)



__all__ = [  #393 (line in Coconut source)
    "Metadata",  #394 (line in Coconut source)
    "Disabled",  #395 (line in Coconut source)
    "Inputs",  #396 (line in Coconut source)
    "Form",  #397 (line in Coconut source)
    "_Ref",  #398 (line in Coconut source)
    "_Lone",  #399 (line in Coconut source)
    "_List",  #400 (line in Coconut source)
    "_Map",  #401 (line in Coconut source)
    "_Metadata",  #402 (line in Coconut source)
    "_Missing",  #403 (line in Coconut source)
    "transform",  #404 (line in Coconut source)
    "monadic",  #405 (line in Coconut source)
    "toFormTree",  #406 (line in Coconut source)
    "children",  #407 (line in Coconut source)
    "ref", "_coconut_op_U7e_U3e",  #408 (line in Coconut source)
    "popRef",  #410 (line in Coconut source)
    "getRef",  #411 (line in Coconut source)
    "getMetadata",  #412 (line in Coconut source)
    "lookupForm",  #413 (line in Coconut source)
    "lookupFormMetadata",  #414 (line in Coconut source)
    "lookupList",  #415 (line in Coconut source)
    "itemOf",  #416 (line in Coconut source)
    "toField",  #417 (line in Coconut source)
    "queryField",  #418 (line in Coconut source)
    "eval_",  #419 (line in Coconut source)
    "formMapView",  #420 (line in Coconut source)
    "debugFormPaths"]  #421 (line in Coconut source)
