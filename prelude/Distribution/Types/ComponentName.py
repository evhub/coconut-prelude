#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4f4491d8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/ComponentName.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.ComponentName: names of a package's components, which say
what kind of component each is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Distribution.Parsec import ParsecParser  #8 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #8 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #9 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #9 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import LibraryName  #10 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import libraryNameStanza  #10 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import libraryNameString  #10 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import parsecLibraryNameComponent  #10 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import prettyLibraryNameComponent  #10 (line in Coconut source)
from prelude.Distribution.Types.LibraryName import showLibraryName  #10 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #18 (line in Coconut source)
from prelude.Text.Parsec import choice  #19 (line in Coconut source)
from prelude.Text.Parsec import string  #19 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #20 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #20 (line in Coconut source)
from prelude.base.deriving import Ord  #21 (line in Coconut source)
from prelude.base.deriving import Read  #21 (line in Coconut source)
from prelude.base.deriving import deriving  #21 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #22 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)


@deriving(Ord, Read)  #26 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ComponentName'))  #27 (line in Coconut source)
class _coconut_union_ComponentName(_coconut.union_base):  #27 (line in Coconut source)
    """
    data ComponentName = CLibName LibraryName | CFLibName UnqualComponentName
        | CExeName UnqualComponentName | CTestName UnqualComponentName
        | CBenchName UnqualComponentName
        deriving (Eq, Ord, Show, Read)
    """  #33 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CLibName], _coconut.typing.Type[CFLibName], _coconut.typing.Type[CExeName], _coconut.typing.Type[CTestName], _coconut.typing.Type[CBenchName]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ComponentName]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('CLibName', 'CFLibName', 'CExeName', 'CTestName', 'CBenchName')  #27 (line in Coconut source)

    if TYPE_CHECKING:  #42 (line in Coconut source)
        @_coconut_tco  #42 (line in Coconut source)
        def __pretty__(self: ComponentName) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            if _coconut.isinstance(self, CLibName):  #44 (line in Coconut source)
                library = self.library  #44 (line in Coconut source)
                return prettyLibraryNameComponent(library)  #44 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text(f"{_kind(self).prefix}:"), pretty(_name(self)))  #45 (line in Coconut source)

    else:  #42 (line in Coconut source)
        @_coconut_tco  #42 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'Doc'}, classdict=_coconut.locals())  #42 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, CLibName):  #44 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, CLibName, 'CLibName', 1)  #44 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_library = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    library = _coconut_match_set_name_library  #44 (line in Coconut source)

                    return _coconut_tail_call_of(prettyLibraryNameComponent)(library)  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #45 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    self = _coconut_match_set_name_self  #45 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text(f"{_kind(self).prefix}:"), pretty(_name(self)))  #45 (line in Coconut source)


            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __parsec__() -> ParsecParser[ComponentName]:  #48 (line in Coconut source)
        return _coconut_tail_call_of(choice)([((_coconut_op_U2a_U3e)(  #48 (line in Coconut source)
                string(kind.prefix + ":"), parsec(UnqualComponentName))).__fmap__(make)  #50 (line in Coconut source)
                for make, kind in _KINDS.items()]  #51 (line in Coconut source)
            + [parsecLibraryNameComponent.__fmap__(CLibName),])  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)
class CLibName(_coconut_union_ComponentName, _coconut.NamedTuple("CLibName", [("library", 'LibraryName')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('library',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        library: LibraryName  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (library,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('library',))  #35 (line in Coconut source)
class CFLibName(_coconut_union_ComponentName, _coconut.NamedTuple("CFLibName", [("name", 'UnqualComponentName')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('name',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        name: UnqualComponentName  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #36 (line in Coconut source)
class CExeName(_coconut_union_ComponentName, _coconut.NamedTuple("CExeName", [("name", 'UnqualComponentName')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: UnqualComponentName  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #37 (line in Coconut source)
class CTestName(_coconut_union_ComponentName, _coconut.NamedTuple("CTestName", [("name", 'UnqualComponentName')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('name',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        name: UnqualComponentName  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #38 (line in Coconut source)
class CBenchName(_coconut_union_ComponentName, _coconut.NamedTuple("CBenchName", [("name", 'UnqualComponentName')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('name',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        name: UnqualComponentName  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #39 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    ComponentName: _coconut.typing.TypeAlias = CLibName | CFLibName | CExeName | CTestName | CBenchName  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_ComponentName.__union_variants__ = (CLibName, CFLibName, CExeName, CTestName, CBenchName)  #27 (line in Coconut source)
    _coconut_union_ComponentName.__union__ = _coconut_union_ComponentName  #27 (line in Coconut source)
    ComponentName = _coconut_union_ComponentName  #27 (line in Coconut source)

class _Kind(_coconut.NamedTuple("_Kind", [("prefix", 'str'), ("stanza", 'str'), ("shown", 'str')])):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('prefix', 'stanza', 'shown')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        prefix: str  #57 (line in Coconut source)
        stanza: str  #57 (line in Coconut source)
        shown: str  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, stanza, shown,) = _coconut.data_field_getters(3)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'stanza', 'shown'))  #57 (line in Coconut source)


_KINDS: T.Dict[T.Any, _Kind] = {  #60 (line in Coconut source)
    CFLibName: _Kind("flib", "foreign-library", "foreign library"),  #61 (line in Coconut source)
    CExeName: _Kind("exe", "executable", "executable"),  #62 (line in Coconut source)
    CBenchName: _Kind("bench", "benchmark", "benchmark"),  #63 (line in Coconut source)
    CTestName: _Kind("test", "test-suite", "test suite")}  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


def _kind(component: ComponentName) -> _Kind:  #68 (line in Coconut source)
    return _KINDS[type(component)]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #68 (line in Coconut source)


def _name(component: ComponentName) -> UnqualComponentName:  #71 (line in Coconut source)
    return T.cast(  #71 (line in Coconut source)
        T.Any, component  #72 (line in Coconut source)
        ).name  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #71 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def showComponentName(component: ComponentName) -> str:  #76 (line in Coconut source)
        """
    showComponentName :: ComponentName -> String
    """  #76 (line in Coconut source)


        if _coconut.isinstance(component, CLibName):  #83 (line in Coconut source)
            library = component.library  #83 (line in Coconut source)
            return showLibraryName(library)  #83 (line in Coconut source)
        return f"{_kind(component).shown} '{prettyShow(_name(component))}'"  #84 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 component', {"component": 'ComponentName', "return": 'str'})  #76 (line in Coconut source)
    def showComponentName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    showComponentName :: ComponentName -> String
    """  #76 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, CLibName):  #83 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, CLibName, 'CLibName', 1)  #83 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_library = _coconut_match_temp_4[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                library = _coconut_match_set_name_library  #83 (line in Coconut source)

                return _coconut_tail_call_of(showLibraryName)(library)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("component" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("component")  #84 (line in Coconut source)
                _coconut_match_set_name_component = _coconut_match_temp_5  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                component = _coconut_match_set_name_component  #84 (line in Coconut source)

                return f"{_kind(component).shown} '{prettyShow(_name(component))}'"  #84 (line in Coconut source)



        if _coconut_match_check_1 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showComponentName', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def componentNameRaw(component: ComponentName) -> str:  #87 (line in Coconut source)
        """
    componentNameRaw :: ComponentName -> String
    """  #87 (line in Coconut source)


        if _coconut.isinstance(component, CLibName):  #94 (line in Coconut source)
            library = component.library  #94 (line in Coconut source)
            return showLibraryName(library)  #94 (line in Coconut source)
        return prettyShow(_name(component))  #95 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 component', {"component": 'ComponentName', "return": 'str'})  #87 (line in Coconut source)
    def componentNameRaw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    componentNameRaw :: ComponentName -> String
    """  #87 (line in Coconut source)


        _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_2:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CLibName):  #94 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, CLibName, 'CLibName', 1)  #94 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_library = _coconut_match_temp_7[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_2 = True  #94 (line in Coconut source)
            if _coconut_match_check_2:  #94 (line in Coconut source)
                library = _coconut_match_set_name_library  #94 (line in Coconut source)

                return _coconut_tail_call_of(showLibraryName)(library)  #94 (line in Coconut source)

        if not _coconut_match_check_2:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("component" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("component")  #95 (line in Coconut source)
                _coconut_match_set_name_component = _coconut_match_temp_8  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_2 = True  #95 (line in Coconut source)
            if _coconut_match_check_2:  #95 (line in Coconut source)
                component = _coconut_match_set_name_component  #95 (line in Coconut source)

                return _coconut_tail_call_of(prettyShow)(_name(component))  #95 (line in Coconut source)



        if _coconut_match_check_2 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def componentNameRaw', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def componentNameStanza(component: ComponentName) -> str:  #98 (line in Coconut source)
        """
    componentNameStanza :: ComponentName -> String
    """  #98 (line in Coconut source)


        if _coconut.isinstance(component, CLibName):  #105 (line in Coconut source)
            library = component.library  #105 (line in Coconut source)
            return libraryNameStanza(library)  #105 (line in Coconut source)
        return f"{_kind(component).stanza} {prettyShow(_name(component))}"  #106 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 component', {"component": 'ComponentName', "return": 'str'})  #98 (line in Coconut source)
    def componentNameStanza(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    componentNameStanza :: ComponentName -> String
    """  #98 (line in Coconut source)


        _coconut_match_check_3 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_3:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, CLibName):  #105 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, CLibName, 'CLibName', 1)  #105 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_library = _coconut_match_temp_10[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_3 = True  #105 (line in Coconut source)
            if _coconut_match_check_3:  #105 (line in Coconut source)
                library = _coconut_match_set_name_library  #105 (line in Coconut source)

                return _coconut_tail_call_of(libraryNameStanza)(library)  #105 (line in Coconut source)

        if not _coconut_match_check_3:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("component" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("component")  #106 (line in Coconut source)
                _coconut_match_set_name_component = _coconut_match_temp_11  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_3 = True  #106 (line in Coconut source)
            if _coconut_match_check_3:  #106 (line in Coconut source)
                component = _coconut_match_set_name_component  #106 (line in Coconut source)

                return f"{_kind(component).stanza} {prettyShow(_name(component))}"  #106 (line in Coconut source)



        if _coconut_match_check_3 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def componentNameStanza', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def componentNameString(component: ComponentName) -> Maybe[UnqualComponentName]:  #109 (line in Coconut source)
        """
    componentNameString :: ComponentName -> Maybe UnqualComponentName
    """  #109 (line in Coconut source)


        if _coconut.isinstance(component, CLibName):  #116 (line in Coconut source)
            library = component.library  #116 (line in Coconut source)
            return libraryNameString(library)  #116 (line in Coconut source)
        return Just(_name(component))  #117 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 component', {"component": 'ComponentName', "return": 'Maybe[UnqualComponentName]'})  #109 (line in Coconut source)
    def componentNameString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    componentNameString :: ComponentName -> Maybe UnqualComponentName
    """  #109 (line in Coconut source)


        _coconut_match_check_4 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_4:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, CLibName):  #116 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, CLibName, 'CLibName', 1)  #116 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_library = _coconut_match_temp_13[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_4 = True  #116 (line in Coconut source)
            if _coconut_match_check_4:  #116 (line in Coconut source)
                library = _coconut_match_set_name_library  #116 (line in Coconut source)

                return _coconut_tail_call_of(libraryNameString)(library)  #116 (line in Coconut source)

        if not _coconut_match_check_4:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("component" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("component")  #117 (line in Coconut source)
                _coconut_match_set_name_component = _coconut_match_temp_14  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_4 = True  #117 (line in Coconut source)
            if _coconut_match_check_4:  #117 (line in Coconut source)
                component = _coconut_match_set_name_component  #117 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_name(component))  #117 (line in Coconut source)



        if _coconut_match_check_4 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def componentNameString', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




__all__ = [  #120 (line in Coconut source)
    "CBenchName",  #121 (line in Coconut source)
    "CExeName",  #122 (line in Coconut source)
    "CFLibName",  #123 (line in Coconut source)
    "CLibName",  #124 (line in Coconut source)
    "ComponentName",  #125 (line in Coconut source)
    "componentNameRaw",  #126 (line in Coconut source)
    "componentNameStanza",  #127 (line in Coconut source)
    "componentNameString",  #128 (line in Coconut source)
    "CTestName",  #129 (line in Coconut source)
    "showComponentName"]  #130 (line in Coconut source)
