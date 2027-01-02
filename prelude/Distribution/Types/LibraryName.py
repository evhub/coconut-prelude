#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7c047b2b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/LibraryName.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.LibraryName: a package's main library, or one with a name.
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



from prelude.Distribution.Parsec import ParsecParser  #5 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #5 (line in Coconut source)
from prelude.Distribution.Pretty import commaSep  #6 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #6 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #6 (line in Coconut source)
from prelude.Distribution.Types.UnqualComponentName import UnqualComponentName  #7 (line in Coconut source)
from prelude.Text.Parsec import char  #8 (line in Coconut source)
from prelude.Text.Parsec import string  #8 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #9 (line in Coconut source)
from prelude.Text.PrettyPrint import braces  #9 (line in Coconut source)
from prelude.Text.PrettyPrint import colon  #9 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #9 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


@deriving(Ord, Read)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LibraryName'))  #17 (line in Coconut source)
class _coconut_union_LibraryName(_coconut.union_base):  #17 (line in Coconut source)
    """
    data LibraryName = LMainLibName | LSubLibName UnqualComponentName
        deriving (Eq, Ord, Show, Read)
    """  #21 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LMainLibName], _coconut.typing.Type[LSubLibName]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LibraryName]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('LMainLibName', 'LSubLibName')  #17 (line in Coconut source)
class LMainLibName(_coconut_union_LibraryName, _coconut.collections.namedtuple("LMainLibName", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class LSubLibName(_coconut_union_LibraryName, _coconut.NamedTuple("LSubLibName", [("name", 'UnqualComponentName')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('name',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        name: UnqualComponentName  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #24 (line in Coconut source)


#: defaultLibName :: LibraryName
if TYPE_CHECKING:  #17 (line in Coconut source)
    LibraryName: _coconut.typing.TypeAlias = LMainLibName | LSubLibName  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_LibraryName.__union_variants__ = (LMainLibName, LSubLibName)  #17 (line in Coconut source)
    _coconut_union_LibraryName.__union__ = _coconut_union_LibraryName  #17 (line in Coconut source)
    LibraryName = _coconut_union_LibraryName  #17 (line in Coconut source)

defaultLibName: LibraryName = LMainLibName()  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


if TYPE_CHECKING:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def prettyLibraryNameComponent(library: LibraryName) -> Doc:  #31 (line in Coconut source)
        """
    prettyLibraryNameComponent :: LibraryName -> Doc
    """  #31 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #31 (line in Coconut source)
            if _coconut.isinstance(library, LMainLibName) or _coconut.isinstance(library, LSubLibName):  #31 (line in Coconut source)
                pass  #31 (line in Coconut source)
            else:  #31 (line in Coconut source)
                _coconut.match_must_be_total(library)  #31 (line in Coconut source)
        if _coconut.isinstance(library, LMainLibName):  #38 (line in Coconut source)
            return text("lib")  #38 (line in Coconut source)
        if _coconut.isinstance(library, LSubLibName):  #39 (line in Coconut source)
            name = library.name  #39 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("lib:"), pretty(name))  #39 (line in Coconut source)


        raise _coconut.NotImplementedError  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    @_coconut_match_params('1 library', {"library": 'LibraryName', "return": 'Doc'})  #31 (line in Coconut source)
    def prettyLibraryNameComponent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
        """
    prettyLibraryNameComponent :: LibraryName -> Doc
    """  #31 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LMainLibName):  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, LMainLibName, 'LMainLibName', 0)  #38 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)

                return _coconut_tail_call_of(text)("lib")  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LSubLibName):  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, LSubLibName, 'LSubLibName', 1)  #39 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                name = _coconut_match_set_name_name  #39 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("lib:"), pretty(name))  #39 (line in Coconut source)



        if _coconut_match_check_0 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prettyLibraryNameComponent', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)




if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def _without(package: object, library: LibraryName) -> object:  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #42 (line in Coconut source)
            if _coconut.isinstance(library, LMainLibName) or _coconut.isinstance(library, LSubLibName):  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(library)  #42 (line in Coconut source)
        if _coconut.isinstance(library, LMainLibName):  #44 (line in Coconut source)
            return package  #44 (line in Coconut source)
        if _coconut.isinstance(library, LSubLibName):  #45 (line in Coconut source)
            name = library.name  #45 (line in Coconut source)
            return text(name.unUnqualComponentName)  #45 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('2 package, library', {"package": 'object', "library": 'LibraryName', "return": 'object'})  #42 (line in Coconut source)
    def _without(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not _coconut_match_check_1:  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("package" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                _coconut_match_set_name_package = _coconut_match_args[0]  #44 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, LMainLibName):  #44 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, LMainLibName, 'LMainLibName', 0)  #44 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_1 = True  #44 (line in Coconut source)
            if _coconut_match_check_1:  #44 (line in Coconut source)
                package = _coconut_match_set_name_package  #44 (line in Coconut source)

                return package  #44 (line in Coconut source)

        if not _coconut_match_check_1:  #45 (line in Coconut source)
            if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LSubLibName):  #45 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, LSubLibName, 'LSubLibName', 1)  #45 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_1 = True  #45 (line in Coconut source)
            if _coconut_match_check_1:  #45 (line in Coconut source)
                name = _coconut_match_set_name_name  #45 (line in Coconut source)

                return _coconut_tail_call_of(text)(name.unUnqualComponentName)  #45 (line in Coconut source)



        if _coconut_match_check_1 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def prettyLibraryNames(package: object, libraries: _coconut.typing.Sequence[LibraryName]) -> Doc:  #48 (line in Coconut source)
        """
    prettyLibraryNames :: Pretty a => a -> NonEmpty LibraryName -> Doc
    -- libraries of a package, as in package:{a,b}
    """  #48 (line in Coconut source)


        _coconut.must_not_be_text(_coconut.matched_text((libraries,)))  #56 (line in Coconut source)
        if _coconut.isinstance(libraries, _coconut.abc.Sequence) and not _coconut.isinstance(libraries, (_coconut.str, _coconut.bytes)) and _coconut.len(libraries) == 1 and _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_item_0 = libraries[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, LMainLibName)  #56 (line in Coconut source)
            return pretty(package)  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((libraries,)))  #57 (line in Coconut source)
        if _coconut.isinstance(libraries, _coconut.abc.Sequence) and not _coconut.isinstance(libraries, (_coconut.str, _coconut.bytes)) and _coconut.len(libraries) == 1 and _coconut.bool():  #57 (line in Coconut source)
            _coconut_case_item_1 = libraries[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, LSubLibName)  #57 (line in Coconut source)
            name = _coconut_case_item_1.name  #57 (line in Coconut source)
            return (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(pretty(package), colon), pretty(name))  #57 (line in Coconut source)
        return ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #58 (line in Coconut source)
            pretty(package), colon), braces(commaSep(map(_coconut_partial(_without, package), libraries)))))  #59 (line in Coconut source)


#: parsecLibraryNameComponent :: CabalParsing m => m LibraryName
else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('0 package, libraries', {"package": 'object', "libraries": '_coconut.typing.Sequence[LibraryName]', "return": 'Doc'})  #48 (line in Coconut source)
    def prettyLibraryNames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """
    prettyLibraryNames :: Pretty a => a -> NonEmpty LibraryName -> Doc
    -- libraries of a package, as in package:{a,b}
    """  #48 (line in Coconut source)


        _coconut_match_check_2 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_2:  #56 (line in Coconut source)
            if not TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("package" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                    _coconut_match_set_name_package = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 1):  #56 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #56 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, LMainLibName):  #56 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, LMainLibName, 'LMainLibName', 0)  #56 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #56 (line in Coconut source)
                                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                    _coconut_match_check_2 = True  #56 (line in Coconut source)
                if _coconut_match_check_2:  #56 (line in Coconut source)
                    package = _coconut_match_set_name_package  #56 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(package, [LMainLibName()])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(package)  #56 (line in Coconut source)

        if not _coconut_match_check_2:  #57 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("package" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                    _coconut_match_set_name_package = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #57 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[0]  #57 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, LSubLibName):  #57 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, LSubLibName, 'LSubLibName', 1)  #57 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #57 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_13[0]  #57 (line in Coconut source)
                                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                    _coconut_match_check_2 = True  #57 (line in Coconut source)
                if _coconut_match_check_2:  #57 (line in Coconut source)
                    package = _coconut_match_set_name_package  #57 (line in Coconut source)
                    name = _coconut_match_set_name_name  #57 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(package, [LSubLibName(name)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(pretty(package), colon), pretty(name))  #57 (line in Coconut source)

        if not _coconut_match_check_2:  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("package" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("libraries" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("package")  #58 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("libraries")  #58 (line in Coconut source)
                _coconut_match_set_name_package = _coconut_match_temp_14  #58 (line in Coconut source)
                _coconut_match_set_name_libraries = _coconut_match_temp_15  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_2 = True  #58 (line in Coconut source)
            if _coconut_match_check_2:  #58 (line in Coconut source)
                package = _coconut_match_set_name_package  #58 (line in Coconut source)
                libraries = _coconut_match_set_name_libraries  #58 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)(pretty(package), colon), braces(commaSep(map(_coconut_partial(_without, package), libraries))))  #59 (line in Coconut source)




        if _coconut_match_check_2 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prettyLibraryNames', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




parsecLibraryNameComponent: ParsecParser[LibraryName] = (_coconut_op_U2a_U3e)(string("lib"), ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(  #64 (line in Coconut source)
    char(":"), parsec(UnqualComponentName))).__fmap__(LSubLibName),  #65 (line in Coconut source)
    pure(defaultLibName))))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    def showLibraryName(library: LibraryName) -> str:  #70 (line in Coconut source)
        """
    showLibraryName :: LibraryName -> String
    """  #70 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #70 (line in Coconut source)
            if _coconut.isinstance(library, LMainLibName) or _coconut.isinstance(library, LSubLibName):  #70 (line in Coconut source)
                pass  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                _coconut.match_must_be_total(library)  #70 (line in Coconut source)
        if _coconut.isinstance(library, LMainLibName):  #77 (line in Coconut source)
            return "library"  #77 (line in Coconut source)
        if _coconut.isinstance(library, LSubLibName):  #78 (line in Coconut source)
            name = library.name  #78 (line in Coconut source)
            return f"library '{prettyShow(name)}'"  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_match_params('1 library', {"library": 'LibraryName', "return": 'str'})  #70 (line in Coconut source)
    def showLibraryName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    showLibraryName :: LibraryName -> String
    """  #70 (line in Coconut source)


        _coconut_match_check_3 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_3:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, LMainLibName):  #77 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, LMainLibName, 'LMainLibName', 0)  #77 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_3 = True  #77 (line in Coconut source)
            if _coconut_match_check_3:  #77 (line in Coconut source)

                return "library"  #77 (line in Coconut source)

        if not _coconut_match_check_3:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, LSubLibName):  #78 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, LSubLibName, 'LSubLibName', 1)  #78 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #78 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_19[0]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_3 = True  #78 (line in Coconut source)
            if _coconut_match_check_3:  #78 (line in Coconut source)
                name = _coconut_match_set_name_name  #78 (line in Coconut source)

                return f"library '{prettyShow(name)}'"  #78 (line in Coconut source)



        if _coconut_match_check_3 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showLibraryName', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




if TYPE_CHECKING:  #81 (line in Coconut source)
    def libraryNameStanza(library: LibraryName) -> str:  #81 (line in Coconut source)
        """
    libraryNameStanza :: LibraryName -> String
    """  #81 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(library, LMainLibName) or _coconut.isinstance(library, LSubLibName):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(library)  #81 (line in Coconut source)
        if _coconut.isinstance(library, LMainLibName):  #88 (line in Coconut source)
            return "library"  #88 (line in Coconut source)
        if _coconut.isinstance(library, LSubLibName):  #89 (line in Coconut source)
            name = library.name  #89 (line in Coconut source)
            return f"library {prettyShow(name)}"  #89 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_match_params('1 library', {"library": 'LibraryName', "return": 'str'})  #81 (line in Coconut source)
    def libraryNameStanza(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    libraryNameStanza :: LibraryName -> String
    """  #81 (line in Coconut source)


        _coconut_match_check_4 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_4:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, LMainLibName):  #88 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, LMainLibName, 'LMainLibName', 0)  #88 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_4 = True  #88 (line in Coconut source)
            if _coconut_match_check_4:  #88 (line in Coconut source)

                return "library"  #88 (line in Coconut source)

        if not _coconut_match_check_4:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, LSubLibName):  #89 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, LSubLibName, 'LSubLibName', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_23[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_4 = True  #89 (line in Coconut source)
            if _coconut_match_check_4:  #89 (line in Coconut source)
                name = _coconut_match_set_name_name  #89 (line in Coconut source)

                return f"library {prettyShow(name)}"  #89 (line in Coconut source)



        if _coconut_match_check_4 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def libraryNameStanza', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def libraryNameString(library: LibraryName) -> Maybe[UnqualComponentName]:  #92 (line in Coconut source)
        """
    libraryNameString :: LibraryName -> Maybe UnqualComponentName
    """  #92 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(library, LMainLibName) or _coconut.isinstance(library, LSubLibName):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(library)  #92 (line in Coconut source)
        if _coconut.isinstance(library, LMainLibName):  #99 (line in Coconut source)
            return nothing  #99 (line in Coconut source)
        if _coconut.isinstance(library, LSubLibName):  #100 (line in Coconut source)
            name = library.name  #100 (line in Coconut source)
            return Just(name)  #100 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('1 library', {"library": 'LibraryName', "return": 'Maybe[UnqualComponentName]'})  #92 (line in Coconut source)
    def libraryNameString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    libraryNameString :: LibraryName -> Maybe UnqualComponentName
    """  #92 (line in Coconut source)


        _coconut_match_check_5 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        if not _coconut_match_check_5:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, LMainLibName):  #99 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, LMainLibName, 'LMainLibName', 0)  #99 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_5 = True  #99 (line in Coconut source)
            if _coconut_match_check_5:  #99 (line in Coconut source)

                return nothing  #99 (line in Coconut source)

        if not _coconut_match_check_5:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, LSubLibName):  #100 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, LSubLibName, 'LSubLibName', 1)  #100 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_5 = True  #100 (line in Coconut source)
            if _coconut_match_check_5:  #100 (line in Coconut source)
                name = _coconut_match_set_name_name  #100 (line in Coconut source)

                return _coconut_tail_call_of(Just)(name)  #100 (line in Coconut source)



        if _coconut_match_check_5 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def libraryNameString', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




if TYPE_CHECKING:  #103 (line in Coconut source)
    def maybeToLibraryName(name: Maybe[UnqualComponentName]) -> LibraryName:  #103 (line in Coconut source)
        """
    maybeToLibraryName :: Maybe UnqualComponentName -> LibraryName
    """  #103 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #103 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #103 (line in Coconut source)
                pass  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(name)  #103 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #110 (line in Coconut source)
            return LMainLibName()  #110 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #111 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #111 (line in Coconut source)
            return LSubLibName(_coconut_case_name_0)  #111 (line in Coconut source)


        raise _coconut.NotImplementedError  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'Maybe[UnqualComponentName]', "return": 'LibraryName'})  #103 (line in Coconut source)
    def maybeToLibraryName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    maybeToLibraryName :: Maybe UnqualComponentName -> LibraryName
    """  #103 (line in Coconut source)


        _coconut_match_check_6 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_6:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #110 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_6 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #110 (line in Coconut source)
                        _coconut_match_check_6 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, Nothing, 'Nothing', 0, ())  #110 (line in Coconut source)
            if _coconut_match_check_6:  #110 (line in Coconut source)

                return LMainLibName()  #110 (line in Coconut source)

        if not _coconut_match_check_6:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #111 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_31[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_6 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #111 (line in Coconut source)
                        _coconut_match_check_6 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, Just, 'Just', 1, ())  #111 (line in Coconut source)
            if _coconut_match_check_6:  #111 (line in Coconut source)
                name = _coconut_match_set_name_name  #111 (line in Coconut source)

                return LSubLibName(name)  #111 (line in Coconut source)



        if not _coconut_match_check_6:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeToLibraryName', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_0)  #103 (line in Coconut source)




__all__ = [  #114 (line in Coconut source)
    "defaultLibName",  #115 (line in Coconut source)
    "LibraryName",  #116 (line in Coconut source)
    "libraryNameStanza",  #117 (line in Coconut source)
    "libraryNameString",  #118 (line in Coconut source)
    "LMainLibName",  #119 (line in Coconut source)
    "LSubLibName",  #120 (line in Coconut source)
    "maybeToLibraryName",  #121 (line in Coconut source)
    "parsecLibraryNameComponent",  #122 (line in Coconut source)
    "prettyLibraryNameComponent",  #123 (line in Coconut source)
    "prettyLibraryNames",  #124 (line in Coconut source)
    "showLibraryName"]  #125 (line in Coconut source)
