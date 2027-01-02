#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x50ba8fd7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/Extension.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.Extension: the versions of Haskell, and the extensions of
the language that a module can turn on.

    LambdaCase                                    # a KnownExtension
    EnableExtension(LambdaCase)                   # what a mode has a list of
    parseExtension("NoImplicitPrelude")           # DisableExtension(ImplicitPrelude)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)


@deriving(Ord, Read)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Language'))  #17 (line in Coconut source)
class _coconut_union_Language(_coconut.union_base):  #17 (line in Coconut source)
    """
    data Language = Haskell98 | Haskell2010 | HaskellAllDisabled
                  | UnknownLanguage String
    -- the version of Haskell that extensions are added to
    """  #22 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Haskell98], _coconut.typing.Type[Haskell2010], _coconut.typing.Type[HaskellAllDisabled], _coconut.typing.Type[UnknownLanguage]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Language]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('Haskell98', 'Haskell2010', 'HaskellAllDisabled', 'UnknownLanguage')  #17 (line in Coconut source)
class Haskell98(_coconut_union_Language, _coconut.collections.namedtuple("Haskell98", ()), _coconut.union_variant):  #23 (line in Coconut source)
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

class Haskell2010(_coconut_union_Language, _coconut.collections.namedtuple("Haskell2010", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

# Without any extensions, even ones that every version has.
class HaskellAllDisabled(_coconut_union_Language, _coconut.collections.namedtuple("HaskellAllDisabled", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class UnknownLanguage(_coconut_union_Language, _coconut.NamedTuple("UnknownLanguage", [("name", 'str')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('name',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        name: str  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #27 (line in Coconut source)


#: knownLanguages :: [Language]
if TYPE_CHECKING:  #17 (line in Coconut source)
    Language: _coconut.typing.TypeAlias = Haskell98 | Haskell2010 | HaskellAllDisabled | UnknownLanguage  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_Language.__union_variants__ = (Haskell98, Haskell2010, HaskellAllDisabled, UnknownLanguage)  #17 (line in Coconut source)
    _coconut_union_Language.__union__ = _coconut_union_Language  #17 (line in Coconut source)
    Language = _coconut_union_Language  #17 (line in Coconut source)

knownLanguages: _coconut.typing.Sequence[Language] = [Haskell98(), Haskell2010()]  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def classifyLanguage(name: str) -> Language:  #34 (line in Coconut source)
    """
    classifyLanguage :: String -> Language
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of({"Haskell98": Haskell98(), "Haskell2010": Haskell2010()}.get)(  #38 (line in Coconut source)
        name, UnknownLanguage(name))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyLanguage)  #34 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    def prettyLanguage(language: Language) -> str:  #43 (line in Coconut source)
        """
    prettyLanguage :: Language -> String
    """  #43 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #43 (line in Coconut source)
            if _coconut.isinstance(language, UnknownLanguage) or _coconut.isinstance(language, Haskell98) or _coconut.isinstance(language, Haskell2010) or _coconut.isinstance(language, HaskellAllDisabled):  #43 (line in Coconut source)
                pass  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                _coconut.match_must_be_total(language)  #43 (line in Coconut source)
        if _coconut.isinstance(language, UnknownLanguage):  #48 (line in Coconut source)
            name = language.name  #48 (line in Coconut source)
            return name  #48 (line in Coconut source)
        if _coconut.isinstance(language, Haskell98):  #49 (line in Coconut source)
            return "Haskell98"  #49 (line in Coconut source)
        if _coconut.isinstance(language, Haskell2010):  #50 (line in Coconut source)
            return "Haskell2010"  #50 (line in Coconut source)
        if _coconut.isinstance(language, HaskellAllDisabled):  #51 (line in Coconut source)
            return "HaskellAllDisabled"  #51 (line in Coconut source)


        raise _coconut.NotImplementedError  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_match_params('1 language', {"language": 'Language', "return": 'str'})  #43 (line in Coconut source)
    def prettyLanguage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    prettyLanguage :: Language -> String
    """  #43 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UnknownLanguage):  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, UnknownLanguage, 'UnknownLanguage', 1)  #48 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                name = _coconut_match_set_name_name  #48 (line in Coconut source)

                return name  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Haskell98):  #49 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Haskell98, 'Haskell98', 0)  #49 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)

                return "Haskell98"  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Haskell2010):  #50 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Haskell2010, 'Haskell2010', 0)  #50 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return "Haskell2010"  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, HaskellAllDisabled):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, HaskellAllDisabled, 'HaskellAllDisabled', 0)  #51 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)

                return "HaskellAllDisabled"  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prettyLanguage', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




@deriving(Ord)  #54 (line in Coconut source)
class KnownExtension(_coconut.NamedTuple("KnownExtension", [("number", 'int'), ("name", 'str')])):  #55 (line in Coconut source)
    """
    data KnownExtension = OverlappingInstances | UndecidableInstances | ...
    -- each one is a value here, with its Haskell name
    """  #59 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('number', 'name')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        number: int  #55 (line in Coconut source)
        name: str  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    def __show__(self) -> str:  #61 (line in Coconut source)
        return self.name  #61 (line in Coconut source)


    def __repr__(self) -> str:  #63 (line in Coconut source)
        return self.name  #63 (line in Coconut source)


    def __fromEnum__(self) -> int:  #65 (line in Coconut source)
        return self.number  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __toEnum__(n: int) -> KnownExtension:  #68 (line in Coconut source)
        return knownExtensionList[n]  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __minBound__() -> KnownExtension:  #71 (line in Coconut source)
        return knownExtensionList[0]  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __maxBound__() -> KnownExtension:  #74 (line in Coconut source)
        return knownExtensionList[-1]  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name'))  #74 (line in Coconut source)

@deriving(Ord)  #77 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Extension'))  #78 (line in Coconut source)
class _coconut_union_Extension(_coconut.union_base):  #78 (line in Coconut source)
    """
    data Extension
        = EnableExtension KnownExtension
        | DisableExtension KnownExtension
        | UnknownExtension String
    """  #84 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EnableExtension], _coconut.typing.Type[DisableExtension], _coconut.typing.Type[UnknownExtension]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Extension]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('EnableExtension', 'DisableExtension', 'UnknownExtension')  #78 (line in Coconut source)
class EnableExtension(_coconut_union_Extension, _coconut.NamedTuple("EnableExtension", [("extension", 'KnownExtension')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('extension',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        extension: KnownExtension  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (extension,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('extension',))  #85 (line in Coconut source)
class DisableExtension(_coconut_union_Extension, _coconut.NamedTuple("DisableExtension", [("extension", 'KnownExtension')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('extension',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        extension: KnownExtension  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (extension,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('extension',))  #86 (line in Coconut source)
class UnknownExtension(_coconut_union_Extension, _coconut.NamedTuple("UnknownExtension", [("name", 'str')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('name',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        name: str  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #87 (line in Coconut source)


# Every extension:


#: Allow overlapping class instances, provided there is a unique most specific
#:  instance for each use.
if TYPE_CHECKING:  #78 (line in Coconut source)
    Extension: _coconut.typing.TypeAlias = EnableExtension | DisableExtension | UnknownExtension  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_Extension.__union_variants__ = (EnableExtension, DisableExtension, UnknownExtension)  #78 (line in Coconut source)
    _coconut_union_Extension.__union__ = _coconut_union_Extension  #78 (line in Coconut source)
    Extension = _coconut_union_Extension  #78 (line in Coconut source)

OverlappingInstances = KnownExtension(0, "OverlappingInstances")  #95 (line in Coconut source)
#: Ignore structural rules guaranteeing the termination of class instance resolution.
UndecidableInstances = KnownExtension(1, "UndecidableInstances")  #97 (line in Coconut source)
#: Implies OverlappingInstances.
IncoherentInstances = KnownExtension(2, "IncoherentInstances")  #99 (line in Coconut source)
#: Allow type signatures in instances.
InstanceSigs = KnownExtension(3, "InstanceSigs")  #101 (line in Coconut source)
#: Deprecated in GHC. Allows recursive bindings in do blocks, using the rec keyword.
DoRec = KnownExtension(4, "DoRec")  #103 (line in Coconut source)
#: Allows recursive bindings using mdo, a variant of do, and rec.
RecursiveDo = KnownExtension(5, "RecursiveDo")  #105 (line in Coconut source)
#: Provide syntax for writing list comprehensions which iterate over several lists
#:  together, like the zipWith family of functions.
ParallelListComp = KnownExtension(6, "ParallelListComp")  #108 (line in Coconut source)
#: Allow multiple parameters in a type class.
MultiParamTypeClasses = KnownExtension(7, "MultiParamTypeClasses")  #110 (line in Coconut source)
#: Enable the dreaded monomorphism restriction.
MonomorphismRestriction = KnownExtension(8, "MonomorphismRestriction")  #112 (line in Coconut source)
#: Allow a specification attached to a multi-parameter type class which indicates that
#:  some parameters are entirely determined by others.
FunctionalDependencies = KnownExtension(9, "FunctionalDependencies")  #115 (line in Coconut source)
#: Like RankNTypes but does not allow a higher-rank type to itself appear on the left
#:  of a function arrow.
Rank2Types = KnownExtension(10, "Rank2Types")  #118 (line in Coconut source)
#: Allow a universally-quantified type to occur on the left of a function arrow.
RankNTypes = KnownExtension(11, "RankNTypes")  #120 (line in Coconut source)
#: Allow data constructors to have polymorphic arguments.
PolymorphicComponents = KnownExtension(12, "PolymorphicComponents")  #122 (line in Coconut source)
#: Allow existentially-quantified data constructors.
ExistentialQuantification = KnownExtension(13, "ExistentialQuantification")  #124 (line in Coconut source)
#: Cause a type variable in a signature, which has an explicit forall quantifier, to
#:  scope over the definition of the accompanying value declaration.
ScopedTypeVariables = KnownExtension(14, "ScopedTypeVariables")  #127 (line in Coconut source)
#: Deprecated, use ScopedTypeVariables instead.
PatternSignatures = KnownExtension(15, "PatternSignatures")  #129 (line in Coconut source)
#: Enable implicit function parameters with dynamic scope.
ImplicitParams = KnownExtension(16, "ImplicitParams")  #131 (line in Coconut source)
#: Relax some restrictions on the form of the context of a type signature.
FlexibleContexts = KnownExtension(17, "FlexibleContexts")  #133 (line in Coconut source)
#: Relax some restrictions on the form of the context of an instance declaration.
FlexibleInstances = KnownExtension(18, "FlexibleInstances")  #135 (line in Coconut source)
#: Allow data type declarations with no constructors.
EmptyDataDecls = KnownExtension(19, "EmptyDataDecls")  #137 (line in Coconut source)
#: Run the C preprocessor on Haskell source code.
CPP = KnownExtension(20, "CPP")  #139 (line in Coconut source)
#: Allow an explicit kind signature giving the kind of types over which a type
#:  variable ranges.
KindSignatures = KnownExtension(21, "KindSignatures")  #142 (line in Coconut source)
#: Enable a form of pattern which forces evaluation before an attempted match, and a
#:  form of strict let/where binding.
BangPatterns = KnownExtension(22, "BangPatterns")  #145 (line in Coconut source)
#: Allow type synonyms in instance heads.
TypeSynonymInstances = KnownExtension(23, "TypeSynonymInstances")  #147 (line in Coconut source)
#: Enable Template Haskell, a system for compile-time metaprogramming.
TemplateHaskell = KnownExtension(24, "TemplateHaskell")  #149 (line in Coconut source)
#: Enable the Foreign Function Interface.
ForeignFunctionInterface = KnownExtension(25, "ForeignFunctionInterface")  #151 (line in Coconut source)
#: Enable arrow notation.
Arrows = KnownExtension(26, "Arrows")  #153 (line in Coconut source)
#: Enable generic type classes, with default instances defined in terms of the
#:  algebraic structure of a type.
Generics = KnownExtension(27, "Generics")  #156 (line in Coconut source)
#: Enable the implicit importing of the module Prelude.
ImplicitPrelude = KnownExtension(28, "ImplicitPrelude")  #158 (line in Coconut source)
#: Enable syntax for implicitly binding local names corresponding to the field names
#:  of a record.
NamedFieldPuns = KnownExtension(29, "NamedFieldPuns")  #161 (line in Coconut source)
#: Enable a form of guard which matches a pattern and binds variables.
PatternGuards = KnownExtension(30, "PatternGuards")  #163 (line in Coconut source)
#: Allow a type declared with newtype to use deriving for any class with an instance
#:  for the underlying type.
GeneralizedNewtypeDeriving = KnownExtension(31, "GeneralizedNewtypeDeriving")  #166 (line in Coconut source)
#: Allow use of any typeclass in deriving clauses.
DeriveAnyClass = KnownExtension(32, "DeriveAnyClass")  #168 (line in Coconut source)
#: Enable the "Trex" extensible records system.
ExtensibleRecords = KnownExtension(33, "ExtensibleRecords")  #170 (line in Coconut source)
#: Enable type synonyms which are transparent in some definitions and opaque
#:  elsewhere, as a way of implementing abstract datatypes.
RestrictedTypeSynonyms = KnownExtension(34, "RestrictedTypeSynonyms")  #173 (line in Coconut source)
#: Enable an alternate syntax for string literals, with string templating.
HereDocuments = KnownExtension(35, "HereDocuments")  #175 (line in Coconut source)
#: Allow the character # as a postfix modifier on identifiers.
MagicHash = KnownExtension(36, "MagicHash")  #177 (line in Coconut source)
#: Binary integer literals.
BinaryLiterals = KnownExtension(37, "BinaryLiterals")  #179 (line in Coconut source)
#: Allow data types and type synonyms which are indexed by types, i.e.
TypeFamilies = KnownExtension(38, "TypeFamilies")  #181 (line in Coconut source)
#: Allow a standalone declaration which invokes the type class deriving mechanism.
StandaloneDeriving = KnownExtension(39, "StandaloneDeriving")  #183 (line in Coconut source)
#: Allow certain Unicode characters to stand for certain ASCII character sequences,
#:  e.g.
UnicodeSyntax = KnownExtension(40, "UnicodeSyntax")  #186 (line in Coconut source)
#: Allow the use of unboxed types as foreign types, e.g.
UnliftedFFITypes = KnownExtension(41, "UnliftedFFITypes")  #188 (line in Coconut source)
#: Defer validity checking of types until after expanding type synonyms, relaxing the
#:  constraints on how synonyms may be used.
LiberalTypeSynonyms = KnownExtension(42, "LiberalTypeSynonyms")  #191 (line in Coconut source)
#: Allow the name of a type constructor, type class, or type variable to be an infix
#:  operator.
TypeOperators = KnownExtension(43, "TypeOperators")  #194 (line in Coconut source)
#: Parallel arrays for Data Parallel Haskell.
ParallelArrays = KnownExtension(44, "ParallelArrays")  #196 (line in Coconut source)
#: Enable syntax for implicitly binding local names corresponding to the field names
#:  of a record.
RecordWildCards = KnownExtension(45, "RecordWildCards")  #199 (line in Coconut source)
#: Deprecated, use NamedFieldPuns instead.
RecordPuns = KnownExtension(46, "RecordPuns")  #201 (line in Coconut source)
#: Allow a record field name to be disambiguated by the type of the record it's in.
DisambiguateRecordFields = KnownExtension(47, "DisambiguateRecordFields")  #203 (line in Coconut source)
#: Enable overloading of string literals using a type class, much like integer
#:  literals.
OverloadedStrings = KnownExtension(48, "OverloadedStrings")  #206 (line in Coconut source)
#: Enable generalized algebraic data types, in which type variables may be
#:  instantiated on a per-constructor basis.
GADTs = KnownExtension(49, "GADTs")  #209 (line in Coconut source)
#: Make pattern bindings monomorphic.
MonoPatBinds = KnownExtension(50, "MonoPatBinds")  #211 (line in Coconut source)
#: Relax the requirements on mutually-recursive polymorphic functions.
RelaxedPolyRec = KnownExtension(51, "RelaxedPolyRec")  #213 (line in Coconut source)
#: Allow default instantiation of polymorphic types in more situations.
ExtendedDefaultRules = KnownExtension(52, "ExtendedDefaultRules")  #215 (line in Coconut source)
#: Enable unboxed tuples.
UnboxedTuples = KnownExtension(53, "UnboxedTuples")  #217 (line in Coconut source)
#: Enable deriving for classes Data.Typeable.Typeable and Data.Generics.Data.
DeriveDataTypeable = KnownExtension(54, "DeriveDataTypeable")  #219 (line in Coconut source)
#: Allow a class method's type to place additional constraints on a class type
#:  variable.
ConstrainedClassMethods = KnownExtension(55, "ConstrainedClassMethods")  #222 (line in Coconut source)
#: Allow imports to say which package they're from.
PackageImports = KnownExtension(56, "PackageImports")  #224 (line in Coconut source)
ImportQualifiedPost = KnownExtension(57, "ImportQualifiedPost")  #225 (line in Coconut source)
LambdaCase = KnownExtension(58, "LambdaCase")  #226 (line in Coconut source)
#: Allow case expressions with no alternatives.
EmptyCase = KnownExtension(59, "EmptyCase")  #228 (line in Coconut source)
#: Deprecated in GHC 6.12 and will be removed in GHC 7.
ImpredicativeTypes = KnownExtension(60, "ImpredicativeTypes")  #230 (line in Coconut source)
#: Change the syntax for qualified infix operators.
NewQualifiedOperators = KnownExtension(61, "NewQualifiedOperators")  #232 (line in Coconut source)
#: Relax the interpretation of left operator sections to allow unary postfix
#:  operators.
PostfixOperators = KnownExtension(62, "PostfixOperators")  #235 (line in Coconut source)
#: Enable quasi-quotation, a mechanism for defining new concrete syntax for
#:  expressions and patterns.
QuasiQuotes = KnownExtension(63, "QuasiQuotes")  #238 (line in Coconut source)
#: Enable generalized list comprehensions, supporting operations such as sorting and
#:  grouping.
TransformListComp = KnownExtension(64, "TransformListComp")  #241 (line in Coconut source)
#: Enable view patterns, which match a value by applying a function and matching on
#:  the result.
ViewPatterns = KnownExtension(65, "ViewPatterns")  #244 (line in Coconut source)
#: Allow XML in expressions and patterns.
XmlSyntax = KnownExtension(66, "XmlSyntax")  #246 (line in Coconut source)
#: Allow regular pattern matching over lists, as discussed in the paper "Regular
#:  Expression Patterns" by Niklas Broberg, Andreas Farre and Josef Svenningsson, from
#:  ICFP '04.
RegularPatterns = KnownExtension(67, "RegularPatterns")  #250 (line in Coconut source)
#: Allow tuples with parts left out, such as (, True).
TupleSections = KnownExtension(68, "TupleSections")  #252 (line in Coconut source)
#: Allows GHC primops, written in C--, to be imported into a Haskell file.
GHCForeignImportPrim = KnownExtension(69, "GHCForeignImportPrim")  #254 (line in Coconut source)
#: Allow patterns of the form n + k.
NPlusKPatterns = KnownExtension(70, "NPlusKPatterns")  #256 (line in Coconut source)
#: Improve the layout rule when if expressions are used in a do block.
DoAndIfThenElse = KnownExtension(71, "DoAndIfThenElse")  #258 (line in Coconut source)
#: Makes much of the Haskell sugar be desugared into calls to the function with a
#:  particular name that is in scope.
RebindableSyntax = KnownExtension(72, "RebindableSyntax")  #261 (line in Coconut source)
#: Make forall a keyword in types, which can be used to give the generalisation
#:  explicitly.
ExplicitForAll = KnownExtension(73, "ExplicitForAll")  #264 (line in Coconut source)
#: Allow contexts to be put on datatypes, e.g.
DatatypeContexts = KnownExtension(74, "DatatypeContexts")  #266 (line in Coconut source)
#: Local (let and where) bindings are monomorphic.
MonoLocalBinds = KnownExtension(75, "MonoLocalBinds")  #268 (line in Coconut source)
#: Enable deriving for the Data.Functor.Functor class.
DeriveFunctor = KnownExtension(76, "DeriveFunctor")  #270 (line in Coconut source)
#: Enable deriving for the Generic and Generic1 classes.
DeriveGeneric = KnownExtension(77, "DeriveGeneric")  #272 (line in Coconut source)
#: Enable deriving for the Data.Traversable.Traversable class.
DeriveTraversable = KnownExtension(78, "DeriveTraversable")  #274 (line in Coconut source)
#: Enable deriving for the Data.Foldable.Foldable class.
DeriveFoldable = KnownExtension(79, "DeriveFoldable")  #276 (line in Coconut source)
#: Enable non-decreasing indentation for do blocks.
NondecreasingIndentation = KnownExtension(80, "NondecreasingIndentation")  #278 (line in Coconut source)
#: Enable interruptible FFI.
InterruptibleFFI = KnownExtension(81, "InterruptibleFFI")  #280 (line in Coconut source)
#: Enable the capi calling convention in the foreign function interface.
CApiFFI = KnownExtension(82, "CApiFFI")  #282 (line in Coconut source)
#: GHCJS FFI extension with convenient import patterns, asynchronous FFI and a JSVal
#:  FFI type.
JavaScriptFFI = KnownExtension(83, "JavaScriptFFI")  #285 (line in Coconut source)
#: Enable explicit namespaces in import/export.
ExplicitNamespaces = KnownExtension(84, "ExplicitNamespaces")  #287 (line in Coconut source)
DataKinds = KnownExtension(85, "DataKinds")  #288 (line in Coconut source)
PolyKinds = KnownExtension(86, "PolyKinds")  #289 (line in Coconut source)
#: Enable the multi-way if-expressions extension to accept conditional expressions
#:  with multiple branches.
MultiWayIf = KnownExtension(87, "MultiWayIf")  #292 (line in Coconut source)
#: Allow imports to be qualified with a safe keyword that requires the imported module
#:  be trusted as according to the Safe Haskell definition of trust.
SafeImports = KnownExtension(88, "SafeImports")  #295 (line in Coconut source)
#: Compile a module in the Safe, Safe Haskell mode -- a restricted form of the Haskell
#:  language to ensure type safety.
Safe = KnownExtension(89, "Safe")  #298 (line in Coconut source)
#: Compile a module in the Trustworthy, Safe Haskell mode -- no restrictions apply but
#:  the module is marked as trusted as long as the package the module resides in is
#:  trusted.
Trustworthy = KnownExtension(90, "Trustworthy")  #302 (line in Coconut source)
#: Allow default signatures in class definitions.
DefaultSignatures = KnownExtension(91, "DefaultSignatures")  #304 (line in Coconut source)
#: Allow constraints to be used as types, of the kind Constraint.
ConstraintKinds = KnownExtension(92, "ConstraintKinds")  #306 (line in Coconut source)
#: Allow role annotations.
RoleAnnotations = KnownExtension(93, "RoleAnnotations")  #308 (line in Coconut source)
#: Enable giving names to parametrized pattern schemes.
PatternSynonyms = KnownExtension(94, "PatternSynonyms")  #310 (line in Coconut source)
#: Allow partial specified type signatures.
PartialTypeSignatures = KnownExtension(95, "PartialTypeSignatures")  #312 (line in Coconut source)
#: This extension treats type variables which start with an underscore as wildcards.
NamedWildCards = KnownExtension(96, "NamedWildCards")  #314 (line in Coconut source)
TypeApplications = KnownExtension(97, "TypeApplications")  #315 (line in Coconut source)
TypeFamilyDependencies = KnownExtension(98, "TypeFamilyDependencies")  #316 (line in Coconut source)
OverloadedLabels = KnownExtension(99, "OverloadedLabels")  #317 (line in Coconut source)
#: Allow several deriving clauses, each with a strategy.
DerivingStrategies = KnownExtension(100, "DerivingStrategies")  #319 (line in Coconut source)
UnboxedSums = KnownExtension(101, "UnboxedSums")  #320 (line in Coconut source)
TypeInType = KnownExtension(102, "TypeInType")  #321 (line in Coconut source)
Strict = KnownExtension(103, "Strict")  #322 (line in Coconut source)
StrictData = KnownExtension(104, "StrictData")  #323 (line in Coconut source)
#: Enable deriving instances via types of the same runtime representation.
DerivingVia = KnownExtension(105, "DerivingVia")  #325 (line in Coconut source)
QuantifiedConstraints = KnownExtension(106, "QuantifiedConstraints")  #326 (line in Coconut source)
BlockArguments = KnownExtension(107, "BlockArguments")  #327 (line in Coconut source)


#: What's above, in order.
knownExtensionList: _coconut.typing.Sequence[KnownExtension] = [  #331 (line in Coconut source)
    OverlappingInstances,  #332 (line in Coconut source)
    UndecidableInstances,  #333 (line in Coconut source)
    IncoherentInstances,  #334 (line in Coconut source)
    InstanceSigs,  #335 (line in Coconut source)
    DoRec,  #336 (line in Coconut source)
    RecursiveDo,  #337 (line in Coconut source)
    ParallelListComp,  #338 (line in Coconut source)
    MultiParamTypeClasses,  #339 (line in Coconut source)
    MonomorphismRestriction,  #340 (line in Coconut source)
    FunctionalDependencies,  #341 (line in Coconut source)
    Rank2Types,  #342 (line in Coconut source)
    RankNTypes,  #343 (line in Coconut source)
    PolymorphicComponents,  #344 (line in Coconut source)
    ExistentialQuantification,  #345 (line in Coconut source)
    ScopedTypeVariables,  #346 (line in Coconut source)
    PatternSignatures,  #347 (line in Coconut source)
    ImplicitParams,  #348 (line in Coconut source)
    FlexibleContexts,  #349 (line in Coconut source)
    FlexibleInstances,  #350 (line in Coconut source)
    EmptyDataDecls,  #351 (line in Coconut source)
    CPP,  #352 (line in Coconut source)
    KindSignatures,  #353 (line in Coconut source)
    BangPatterns,  #354 (line in Coconut source)
    TypeSynonymInstances,  #355 (line in Coconut source)
    TemplateHaskell,  #356 (line in Coconut source)
    ForeignFunctionInterface,  #357 (line in Coconut source)
    Arrows,  #358 (line in Coconut source)
    Generics,  #359 (line in Coconut source)
    ImplicitPrelude,  #360 (line in Coconut source)
    NamedFieldPuns,  #361 (line in Coconut source)
    PatternGuards,  #362 (line in Coconut source)
    GeneralizedNewtypeDeriving,  #363 (line in Coconut source)
    DeriveAnyClass,  #364 (line in Coconut source)
    ExtensibleRecords,  #365 (line in Coconut source)
    RestrictedTypeSynonyms,  #366 (line in Coconut source)
    HereDocuments,  #367 (line in Coconut source)
    MagicHash,  #368 (line in Coconut source)
    BinaryLiterals,  #369 (line in Coconut source)
    TypeFamilies,  #370 (line in Coconut source)
    StandaloneDeriving,  #371 (line in Coconut source)
    UnicodeSyntax,  #372 (line in Coconut source)
    UnliftedFFITypes,  #373 (line in Coconut source)
    LiberalTypeSynonyms,  #374 (line in Coconut source)
    TypeOperators,  #375 (line in Coconut source)
    ParallelArrays,  #376 (line in Coconut source)
    RecordWildCards,  #377 (line in Coconut source)
    RecordPuns,  #378 (line in Coconut source)
    DisambiguateRecordFields,  #379 (line in Coconut source)
    OverloadedStrings,  #380 (line in Coconut source)
    GADTs,  #381 (line in Coconut source)
    MonoPatBinds,  #382 (line in Coconut source)
    RelaxedPolyRec,  #383 (line in Coconut source)
    ExtendedDefaultRules,  #384 (line in Coconut source)
    UnboxedTuples,  #385 (line in Coconut source)
    DeriveDataTypeable,  #386 (line in Coconut source)
    ConstrainedClassMethods,  #387 (line in Coconut source)
    PackageImports,  #388 (line in Coconut source)
    ImportQualifiedPost,  #389 (line in Coconut source)
    LambdaCase,  #390 (line in Coconut source)
    EmptyCase,  #391 (line in Coconut source)
    ImpredicativeTypes,  #392 (line in Coconut source)
    NewQualifiedOperators,  #393 (line in Coconut source)
    PostfixOperators,  #394 (line in Coconut source)
    QuasiQuotes,  #395 (line in Coconut source)
    TransformListComp,  #396 (line in Coconut source)
    ViewPatterns,  #397 (line in Coconut source)
    XmlSyntax,  #398 (line in Coconut source)
    RegularPatterns,  #399 (line in Coconut source)
    TupleSections,  #400 (line in Coconut source)
    GHCForeignImportPrim,  #401 (line in Coconut source)
    NPlusKPatterns,  #402 (line in Coconut source)
    DoAndIfThenElse,  #403 (line in Coconut source)
    RebindableSyntax,  #404 (line in Coconut source)
    ExplicitForAll,  #405 (line in Coconut source)
    DatatypeContexts,  #406 (line in Coconut source)
    MonoLocalBinds,  #407 (line in Coconut source)
    DeriveFunctor,  #408 (line in Coconut source)
    DeriveGeneric,  #409 (line in Coconut source)
    DeriveTraversable,  #410 (line in Coconut source)
    DeriveFoldable,  #411 (line in Coconut source)
    NondecreasingIndentation,  #412 (line in Coconut source)
    InterruptibleFFI,  #413 (line in Coconut source)
    CApiFFI,  #414 (line in Coconut source)
    JavaScriptFFI,  #415 (line in Coconut source)
    ExplicitNamespaces,  #416 (line in Coconut source)
    DataKinds,  #417 (line in Coconut source)
    PolyKinds,  #418 (line in Coconut source)
    MultiWayIf,  #419 (line in Coconut source)
    SafeImports,  #420 (line in Coconut source)
    Safe,  #421 (line in Coconut source)
    Trustworthy,  #422 (line in Coconut source)
    DefaultSignatures,  #423 (line in Coconut source)
    ConstraintKinds,  #424 (line in Coconut source)
    RoleAnnotations,  #425 (line in Coconut source)
    PatternSynonyms,  #426 (line in Coconut source)
    PartialTypeSignatures,  #427 (line in Coconut source)
    NamedWildCards,  #428 (line in Coconut source)
    TypeApplications,  #429 (line in Coconut source)
    TypeFamilyDependencies,  #430 (line in Coconut source)
    OverloadedLabels,  #431 (line in Coconut source)
    DerivingStrategies,  #432 (line in Coconut source)
    UnboxedSums,  #433 (line in Coconut source)
    TypeInType,  #434 (line in Coconut source)
    Strict,  #435 (line in Coconut source)
    StrictData,  #436 (line in Coconut source)
    DerivingVia,  #437 (line in Coconut source)
    QuantifiedConstraints,  #438 (line in Coconut source)
    BlockArguments]  #439 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #331 (line in Coconut source)

_BY_NAME = {e.name: e for e in knownExtensionList}  #442 (line in Coconut source)


#: knownExtensions :: [Extension]
#: -- each of them, turned on and turned off
knownExtensions: _coconut.typing.Sequence[Extension] = [  #447 (line in Coconut source)
    x for e in knownExtensionList for x in (EnableExtension(e), DisableExtension(e))]  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #447 (line in Coconut source)


#: deprecatedExtensions :: [(Extension, Maybe Extension)]
#: -- with what replaces each of them
deprecatedExtensions: _coconut.typing.Sequence[((_coconut.typing.Tuple[Extension, Maybe[Extension]]))] = [  #454 (line in Coconut source)
    (EnableExtension(RecordPuns), Just(EnableExtension(NamedFieldPuns))),  #455 (line in Coconut source)
    (EnableExtension(PatternSignatures), Just(EnableExtension(ScopedTypeVariables)))]  #456 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #454 (line in Coconut source)


#: glasgowExts :: [Extension]
#: -- what -fglasgow-exts turns on
glasgowExts: _coconut.typing.Sequence[Extension] = [  #462 (line in Coconut source)
    EnableExtension(e)  #463 (line in Coconut source)
    for e in [  #464 (line in Coconut source)
        ForeignFunctionInterface,  #465 (line in Coconut source)
        UnliftedFFITypes,  #466 (line in Coconut source)
        GADTs,  #467 (line in Coconut source)
        ImplicitParams,  #468 (line in Coconut source)
        ScopedTypeVariables,  #469 (line in Coconut source)
        UnboxedTuples,  #470 (line in Coconut source)
        TypeSynonymInstances,  #471 (line in Coconut source)
        StandaloneDeriving,  #472 (line in Coconut source)
        DeriveDataTypeable,  #473 (line in Coconut source)
        FlexibleContexts,  #474 (line in Coconut source)
        FlexibleInstances,  #475 (line in Coconut source)
        ConstrainedClassMethods,  #476 (line in Coconut source)
        MultiParamTypeClasses,  #477 (line in Coconut source)
        FunctionalDependencies,  #478 (line in Coconut source)
        MagicHash,  #479 (line in Coconut source)
        PolymorphicComponents,  #480 (line in Coconut source)
        ExistentialQuantification,  #481 (line in Coconut source)
        UnicodeSyntax,  #482 (line in Coconut source)
        PostfixOperators,  #483 (line in Coconut source)
        PatternGuards,  #484 (line in Coconut source)
        LiberalTypeSynonyms,  #485 (line in Coconut source)
        RankNTypes,  #486 (line in Coconut source)
        ImpredicativeTypes,  #487 (line in Coconut source)
        TypeOperators,  #488 (line in Coconut source)
        RecursiveDo,  #489 (line in Coconut source)
        ParallelListComp,  #490 (line in Coconut source)
        EmptyDataDecls,  #491 (line in Coconut source)
        KindSignatures,  #492 (line in Coconut source)
        GeneralizedNewtypeDeriving,  #493 (line in Coconut source)
        TypeFamilies]]  #494 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #462 (line in Coconut source)


#: ghcDefault :: [Extension]
#: -- what GHC turns on by itself
ghcDefault: _coconut.typing.Sequence[Extension] = [  #501 (line in Coconut source)
    EnableExtension(e) for e in [  #502 (line in Coconut source)
        NondecreasingIndentation, MonomorphismRestriction, MonoPatBinds, ImplicitPrelude]]  #503 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #501 (line in Coconut source)


# What extensions are called:


def classifyExtension(name: str) -> Extension:  #511 (line in Coconut source)
    """
    classifyExtension :: String -> Extension
    -- NoX turns X off
    """  #515 (line in Coconut source)
    return (  #516 (line in Coconut source)
        EnableExtension(_BY_NAME[name])  #517 (line in Coconut source)
        if name in _BY_NAME  #518 (line in Coconut source)
        else DisableExtension(_BY_NAME[name[2:]])  #519 (line in Coconut source)
        if name.startswith("No") and name[2:] in _BY_NAME  #520 (line in Coconut source)
        else UnknownExtension(name))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyExtension)  #511 (line in Coconut source)


def parseExtension(name: str) -> Extension:  #525 (line in Coconut source)
    """
    parseExtension :: String -> Extension
    -- the same, with spaces around it
    """  #529 (line in Coconut source)
    _coconut_where_found_0 = classifyExtension(name.strip())  #533 (line in Coconut source)


    return (  #530 (line in Coconut source)
        UnknownExtension(name) if (_coconut.isinstance)(_coconut_where_found_0, UnknownExtension) else _coconut_where_found_0)  #531 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseExtension)  #525 (line in Coconut source)


if TYPE_CHECKING:  #536 (line in Coconut source)
    def prettyExtension(extension: Extension) -> str:  #536 (line in Coconut source)
        """
    prettyExtension :: Extension -> String
    """  #536 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #536 (line in Coconut source)
            if _coconut.isinstance(extension, EnableExtension) or _coconut.isinstance(extension, DisableExtension) or _coconut.isinstance(extension, UnknownExtension):  #536 (line in Coconut source)
                pass  #536 (line in Coconut source)
            else:  #536 (line in Coconut source)
                _coconut.match_must_be_total(extension)  #536 (line in Coconut source)
        if _coconut.isinstance(extension, EnableExtension):  #541 (line in Coconut source)
            _coconut_case_e_0 = extension.extension  #541 (line in Coconut source)
            return _coconut_case_e_0.name  #541 (line in Coconut source)
        if _coconut.isinstance(extension, DisableExtension):  #542 (line in Coconut source)
            _coconut_case_e_1 = extension.extension  #542 (line in Coconut source)
            return "No" + _coconut_case_e_1.name  #542 (line in Coconut source)
        if _coconut.isinstance(extension, UnknownExtension):  #543 (line in Coconut source)
            name = extension.name  #543 (line in Coconut source)
            return name  #543 (line in Coconut source)


        # What extensions bring with them:


        raise _coconut.NotImplementedError  #536 (line in Coconut source)
else:  #536 (line in Coconut source)
    @_coconut_match_params('1 extension', {"extension": 'Extension', "return": 'str'})  #536 (line in Coconut source)
    def prettyExtension(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #536 (line in Coconut source)
        """
    prettyExtension :: Extension -> String
    """  #536 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #536 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #536 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #536 (line in Coconut source)
        if not _coconut_match_check_1:  #541 (line in Coconut source)
            if _coconut_match_args_len == 1:  #541 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #541 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, EnableExtension):  #541 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, EnableExtension, 'EnableExtension', 1)  #541 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #541 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_9[0]  #541 (line in Coconut source)
                        if not _coconut_match_kwargs:  #541 (line in Coconut source)
                            _coconut_match_check_1 = True  #541 (line in Coconut source)
            if _coconut_match_check_1:  #541 (line in Coconut source)
                e = _coconut_match_set_name_e  #541 (line in Coconut source)

                return e.name  #541 (line in Coconut source)

        if not _coconut_match_check_1:  #542 (line in Coconut source)
            if _coconut_match_args_len == 1:  #542 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #542 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DisableExtension):  #542 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, DisableExtension, 'DisableExtension', 1)  #542 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #542 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_11[0]  #542 (line in Coconut source)
                        if not _coconut_match_kwargs:  #542 (line in Coconut source)
                            _coconut_match_check_1 = True  #542 (line in Coconut source)
            if _coconut_match_check_1:  #542 (line in Coconut source)
                e = _coconut_match_set_name_e  #542 (line in Coconut source)

                return "No" + e.name  #542 (line in Coconut source)

        if not _coconut_match_check_1:  #543 (line in Coconut source)
            if _coconut_match_args_len == 1:  #543 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #543 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, UnknownExtension):  #543 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, UnknownExtension, 'UnknownExtension', 1)  #543 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #543 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #543 (line in Coconut source)
                        if not _coconut_match_kwargs:  #543 (line in Coconut source)
                            _coconut_match_check_1 = True  #543 (line in Coconut source)
            if _coconut_match_check_1:  #543 (line in Coconut source)
                name = _coconut_match_set_name_name  #543 (line in Coconut source)

                return name  #543 (line in Coconut source)






        if _coconut_match_check_1 is False:  #536 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def prettyExtension', _coconut_match_args, _coconut_match_kwargs)  #536 (line in Coconut source)




_IMPLIED: T.Mapping[KnownExtension, _coconut.typing.Sequence[KnownExtension]] = {  #549 (line in Coconut source)
    TypeFamilies: [KindSignatures,],  #550 (line in Coconut source)
    ScopedTypeVariables: [TypeOperators, ExplicitForAll],  #551 (line in Coconut source)
    XmlSyntax: [RegularPatterns,],  #552 (line in Coconut source)
    RegularPatterns: [PatternGuards,],  #553 (line in Coconut source)
    RankNTypes: [Rank2Types, ExplicitForAll],  #554 (line in Coconut source)
    Rank2Types: [PolymorphicComponents, ExplicitForAll],  #555 (line in Coconut source)
    PolymorphicComponents: [ExplicitForAll,],  #556 (line in Coconut source)
    LiberalTypeSynonyms: [ExplicitForAll,],  #557 (line in Coconut source)
    ExistentialQuantification: [ExplicitForAll,],  #558 (line in Coconut source)
    ImpredicativeTypes: [ExplicitForAll,],  #559 (line in Coconut source)
    PolyKinds: [KindSignatures,],  #560 (line in Coconut source)
    TypeFamilyDependencies: [TypeFamilies,],  #561 (line in Coconut source)
    TypeInType: [PolyKinds, DataKinds, KindSignatures],  #562 (line in Coconut source)
    TypeOperators: [ExplicitNamespaces,],  #563 (line in Coconut source)
    RecordPuns: [NamedFieldPuns,],  #564 (line in Coconut source)
    PatternSignatures: [ScopedTypeVariables,],  #565 (line in Coconut source)
    DerivingVia: [DerivingStrategies,]}  #566 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #549 (line in Coconut source)


def impliesExts(extensions: _coconut.typing.Sequence[KnownExtension]) -> T.List[KnownExtension]:  #570 (line in Coconut source)
    """
    impliesExts :: [KnownExtension] -> [KnownExtension]
    -- with everything that they imply, and what that implies
    """  #574 (line in Coconut source)
    _coconut_where_more_0 = [  #578 (line in Coconut source)
        e for x in extensions for e in _IMPLIED.get(x, []) if e not in extensions]  #579 (line in Coconut source)


    return (  #575 (line in Coconut source)
        [*extensions, *impliesExts(_coconut_where_more_0)] if _coconut_where_more_0 else [*extensions,])  #576 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(impliesExts)  #570 (line in Coconut source)


_ALWAYS: _coconut.typing.Sequence[KnownExtension] = [MonomorphismRestriction, MonoPatBinds, ImplicitPrelude]  #583 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #583 (line in Coconut source)


if TYPE_CHECKING:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def _extensions_of(language: Language) -> _coconut.typing.Sequence[KnownExtension]:  #586 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #586 (line in Coconut source)
            if _coconut.isinstance(language, Haskell98) or _coconut.isinstance(language, Haskell2010) or _coconut.isinstance(language, HaskellAllDisabled) or _coconut.isinstance(language, UnknownLanguage):  #586 (line in Coconut source)
                pass  #586 (line in Coconut source)
            else:  #586 (line in Coconut source)
                _coconut.match_must_be_total(language)  #586 (line in Coconut source)
        if _coconut.isinstance(language, Haskell98):  #588 (line in Coconut source)
            return [NPlusKPatterns, *_ALWAYS]  #588 (line in Coconut source)
        if _coconut.isinstance(language, Haskell2010):  #589 (line in Coconut source)
            return [DoAndIfThenElse,  #590 (line in Coconut source)
                PatternGuards,  #591 (line in Coconut source)
                ForeignFunctionInterface,  #592 (line in Coconut source)
                EmptyDataDecls,  #593 (line in Coconut source)
                *_ALWAYS]  #594 (line in Coconut source)
        if _coconut.isinstance(language, HaskellAllDisabled):  #596 (line in Coconut source)
            return []  #596 (line in Coconut source)
        if _coconut.isinstance(language, UnknownLanguage):  #597 (line in Coconut source)
            name = language.name  #597 (line in Coconut source)
            return error(f"toExtensionList: Unknown language {name}")  #597 (line in Coconut source)


        raise _coconut.NotImplementedError  #586 (line in Coconut source)
else:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    @_coconut_match_params('1 language', {"language": 'Language', "return": '_coconut.typing.Sequence[KnownExtension]'})  #586 (line in Coconut source)
    def _extensions_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #586 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
        if not _coconut_match_check_2:  #588 (line in Coconut source)
            if _coconut_match_args_len == 1:  #588 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Haskell98):  #588 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Haskell98, 'Haskell98', 0)  #588 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #588 (line in Coconut source)
                            _coconut_match_check_2 = True  #588 (line in Coconut source)
            if _coconut_match_check_2:  #588 (line in Coconut source)

                return [NPlusKPatterns, *_ALWAYS]  #588 (line in Coconut source)

        if not _coconut_match_check_2:  #589 (line in Coconut source)
            if _coconut_match_args_len == 1:  #589 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #589 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Haskell2010):  #589 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Haskell2010, 'Haskell2010', 0)  #589 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #589 (line in Coconut source)
                        if not _coconut_match_kwargs:  #589 (line in Coconut source)
                            _coconut_match_check_2 = True  #589 (line in Coconut source)
            if _coconut_match_check_2:  #589 (line in Coconut source)

                return [DoAndIfThenElse,  #590 (line in Coconut source)
                    PatternGuards,  #591 (line in Coconut source)
                    ForeignFunctionInterface,  #592 (line in Coconut source)
                    EmptyDataDecls,  #593 (line in Coconut source)
                    *_ALWAYS]  #594 (line in Coconut source)

        if not _coconut_match_check_2:  #596 (line in Coconut source)
            if _coconut_match_args_len == 1:  #596 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #596 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, HaskellAllDisabled):  #596 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, HaskellAllDisabled, 'HaskellAllDisabled', 0)  #596 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #596 (line in Coconut source)
                        if not _coconut_match_kwargs:  #596 (line in Coconut source)
                            _coconut_match_check_2 = True  #596 (line in Coconut source)
            if _coconut_match_check_2:  #596 (line in Coconut source)

                return []  #596 (line in Coconut source)

        if not _coconut_match_check_2:  #597 (line in Coconut source)
            if _coconut_match_args_len == 1:  #597 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #597 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, UnknownLanguage):  #597 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, UnknownLanguage, 'UnknownLanguage', 1)  #597 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #597 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #597 (line in Coconut source)
                        if not _coconut_match_kwargs:  #597 (line in Coconut source)
                            _coconut_match_check_2 = True  #597 (line in Coconut source)
            if _coconut_match_check_2:  #597 (line in Coconut source)
                name = _coconut_match_set_name_name  #597 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"toExtensionList: Unknown language {name}")  #597 (line in Coconut source)



        if _coconut_match_check_2 is False:  #586 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _extensions_of', _coconut_match_args, _coconut_match_kwargs)  #586 (line in Coconut source)




@_coconut_tco  #600 (line in Coconut source)
def toExtensionList(  #600 (line in Coconut source)
    language: Language,  #601 (line in Coconut source)
    extensions: _coconut.typing.Sequence[Extension]  #602 (line in Coconut source)
    ) -> T.List[KnownExtension]:  #603 (line in Coconut source)
    """
    toExtensionList :: Language -> [Extension] -> [KnownExtension]
    -- everything that's on, where later extensions go over earlier ones
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(impliesExts)(  #608 (line in Coconut source)
        [*dict.fromkeys(reduce(_changed, extensions, [*_extensions_of(language),])),])  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toExtensionList)  #600 (line in Coconut source)


if TYPE_CHECKING:  #613 (line in Coconut source)
    def _changed(on: _coconut.typing.Sequence[KnownExtension], extension: Extension) -> _coconut.typing.Sequence[KnownExtension]:  #613 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #613 (line in Coconut source)
            if _coconut.isinstance(extension, EnableExtension) or _coconut.isinstance(extension, DisableExtension) or _coconut.isinstance(extension, UnknownExtension):  #613 (line in Coconut source)
                pass  #613 (line in Coconut source)
            else:  #613 (line in Coconut source)
                _coconut.match_must_be_total(extension)  #613 (line in Coconut source)
        if _coconut.isinstance(extension, EnableExtension):  #615 (line in Coconut source)
            _coconut_case_x_0 = extension.extension  #615 (line in Coconut source)
            return [_coconut_case_x_0, *on]  #615 (line in Coconut source)
        if _coconut.isinstance(extension, DisableExtension):  #616 (line in Coconut source)
            _coconut_case_x_1 = extension.extension  #616 (line in Coconut source)
            return [e for e in on if e != _coconut_case_x_1]  #616 (line in Coconut source)
        if _coconut.isinstance(extension, UnknownExtension):  #617 (line in Coconut source)
            return on  #617 (line in Coconut source)


        raise _coconut.NotImplementedError  #613 (line in Coconut source)
else:  #613 (line in Coconut source)
    @_coconut_match_params('2 on, extension', {"on": '_coconut.typing.Sequence[KnownExtension]', "extension": 'Extension', "return": '_coconut.typing.Sequence[KnownExtension]'})  #613 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #613 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #613 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #613 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #613 (line in Coconut source)
        if not _coconut_match_check_3:  #615 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("on" not in _coconut_match_kwargs):  #615 (line in Coconut source)
                _coconut_match_set_name_on = _coconut_match_args[0]  #615 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #615 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, EnableExtension):  #615 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, EnableExtension, 'EnableExtension', 1)  #615 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #615 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #615 (line in Coconut source)
                        if not _coconut_match_kwargs:  #615 (line in Coconut source)
                            _coconut_match_check_3 = True  #615 (line in Coconut source)
            if _coconut_match_check_3:  #615 (line in Coconut source)
                on = _coconut_match_set_name_on  #615 (line in Coconut source)
                x = _coconut_match_set_name_x  #615 (line in Coconut source)

                return [x, *on]  #615 (line in Coconut source)

        if not _coconut_match_check_3:  #616 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("on" not in _coconut_match_kwargs):  #616 (line in Coconut source)
                _coconut_match_set_name_on = _coconut_match_args[0]  #616 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #616 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, DisableExtension):  #616 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, DisableExtension, 'DisableExtension', 1)  #616 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #616 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #616 (line in Coconut source)
                        if not _coconut_match_kwargs:  #616 (line in Coconut source)
                            _coconut_match_check_3 = True  #616 (line in Coconut source)
            if _coconut_match_check_3:  #616 (line in Coconut source)
                on = _coconut_match_set_name_on  #616 (line in Coconut source)
                x = _coconut_match_set_name_x  #616 (line in Coconut source)

                return [e for e in on if e != x]  #616 (line in Coconut source)

        if not _coconut_match_check_3:  #617 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("on" not in _coconut_match_kwargs):  #617 (line in Coconut source)
                _coconut_match_set_name_on = _coconut_match_args[0]  #617 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #617 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, UnknownExtension):  #617 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, UnknownExtension, 'UnknownExtension', 1)  #617 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #617 (line in Coconut source)
                        if not _coconut_match_kwargs:  #617 (line in Coconut source)
                            _coconut_match_check_3 = True  #617 (line in Coconut source)
            if _coconut_match_check_3:  #617 (line in Coconut source)
                on = _coconut_match_set_name_on  #617 (line in Coconut source)

                return on  #617 (line in Coconut source)



        if _coconut_match_check_3 is False:  #613 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs)  #613 (line in Coconut source)




__all__ = [  #620 (line in Coconut source)
    "Arrows",  #621 (line in Coconut source)
    "BangPatterns",  #622 (line in Coconut source)
    "BinaryLiterals",  #623 (line in Coconut source)
    "BlockArguments",  #624 (line in Coconut source)
    "CApiFFI",  #625 (line in Coconut source)
    "classifyExtension",  #626 (line in Coconut source)
    "classifyLanguage",  #627 (line in Coconut source)
    "ConstrainedClassMethods",  #628 (line in Coconut source)
    "ConstraintKinds",  #629 (line in Coconut source)
    "CPP",  #630 (line in Coconut source)
    "DataKinds",  #631 (line in Coconut source)
    "DatatypeContexts",  #632 (line in Coconut source)
    "DefaultSignatures",  #633 (line in Coconut source)
    "deprecatedExtensions",  #634 (line in Coconut source)
    "DeriveAnyClass",  #635 (line in Coconut source)
    "DeriveDataTypeable",  #636 (line in Coconut source)
    "DeriveFoldable",  #637 (line in Coconut source)
    "DeriveFunctor",  #638 (line in Coconut source)
    "DeriveGeneric",  #639 (line in Coconut source)
    "DeriveTraversable",  #640 (line in Coconut source)
    "DerivingStrategies",  #641 (line in Coconut source)
    "DerivingVia",  #642 (line in Coconut source)
    "DisableExtension",  #643 (line in Coconut source)
    "DisambiguateRecordFields",  #644 (line in Coconut source)
    "DoAndIfThenElse",  #645 (line in Coconut source)
    "DoRec",  #646 (line in Coconut source)
    "EmptyCase",  #647 (line in Coconut source)
    "EmptyDataDecls",  #648 (line in Coconut source)
    "EnableExtension",  #649 (line in Coconut source)
    "ExistentialQuantification",  #650 (line in Coconut source)
    "ExplicitForAll",  #651 (line in Coconut source)
    "ExplicitNamespaces",  #652 (line in Coconut source)
    "ExtendedDefaultRules",  #653 (line in Coconut source)
    "ExtensibleRecords",  #654 (line in Coconut source)
    "Extension",  #655 (line in Coconut source)
    "FlexibleContexts",  #656 (line in Coconut source)
    "FlexibleInstances",  #657 (line in Coconut source)
    "ForeignFunctionInterface",  #658 (line in Coconut source)
    "FunctionalDependencies",  #659 (line in Coconut source)
    "GADTs",  #660 (line in Coconut source)
    "GeneralizedNewtypeDeriving",  #661 (line in Coconut source)
    "Generics",  #662 (line in Coconut source)
    "ghcDefault",  #663 (line in Coconut source)
    "GHCForeignImportPrim",  #664 (line in Coconut source)
    "glasgowExts",  #665 (line in Coconut source)
    "Haskell2010",  #666 (line in Coconut source)
    "Haskell98",  #667 (line in Coconut source)
    "HaskellAllDisabled",  #668 (line in Coconut source)
    "HereDocuments",  #669 (line in Coconut source)
    "ImplicitParams",  #670 (line in Coconut source)
    "ImplicitPrelude",  #671 (line in Coconut source)
    "impliesExts",  #672 (line in Coconut source)
    "ImportQualifiedPost",  #673 (line in Coconut source)
    "ImpredicativeTypes",  #674 (line in Coconut source)
    "IncoherentInstances",  #675 (line in Coconut source)
    "InstanceSigs",  #676 (line in Coconut source)
    "InterruptibleFFI",  #677 (line in Coconut source)
    "JavaScriptFFI",  #678 (line in Coconut source)
    "KindSignatures",  #679 (line in Coconut source)
    "KnownExtension",  #680 (line in Coconut source)
    "knownExtensionList",  #681 (line in Coconut source)
    "knownExtensions",  #682 (line in Coconut source)
    "knownLanguages",  #683 (line in Coconut source)
    "LambdaCase",  #684 (line in Coconut source)
    "Language",  #685 (line in Coconut source)
    "LiberalTypeSynonyms",  #686 (line in Coconut source)
    "MagicHash",  #687 (line in Coconut source)
    "MonoLocalBinds",  #688 (line in Coconut source)
    "MonomorphismRestriction",  #689 (line in Coconut source)
    "MonoPatBinds",  #690 (line in Coconut source)
    "MultiParamTypeClasses",  #691 (line in Coconut source)
    "MultiWayIf",  #692 (line in Coconut source)
    "NamedFieldPuns",  #693 (line in Coconut source)
    "NamedWildCards",  #694 (line in Coconut source)
    "NewQualifiedOperators",  #695 (line in Coconut source)
    "NondecreasingIndentation",  #696 (line in Coconut source)
    "NPlusKPatterns",  #697 (line in Coconut source)
    "OverlappingInstances",  #698 (line in Coconut source)
    "OverloadedLabels",  #699 (line in Coconut source)
    "OverloadedStrings",  #700 (line in Coconut source)
    "PackageImports",  #701 (line in Coconut source)
    "ParallelArrays",  #702 (line in Coconut source)
    "ParallelListComp",  #703 (line in Coconut source)
    "parseExtension",  #704 (line in Coconut source)
    "PartialTypeSignatures",  #705 (line in Coconut source)
    "PatternGuards",  #706 (line in Coconut source)
    "PatternSignatures",  #707 (line in Coconut source)
    "PatternSynonyms",  #708 (line in Coconut source)
    "PolyKinds",  #709 (line in Coconut source)
    "PolymorphicComponents",  #710 (line in Coconut source)
    "PostfixOperators",  #711 (line in Coconut source)
    "prettyExtension",  #712 (line in Coconut source)
    "prettyLanguage",  #713 (line in Coconut source)
    "QuantifiedConstraints",  #714 (line in Coconut source)
    "QuasiQuotes",  #715 (line in Coconut source)
    "Rank2Types",  #716 (line in Coconut source)
    "RankNTypes",  #717 (line in Coconut source)
    "RebindableSyntax",  #718 (line in Coconut source)
    "RecordPuns",  #719 (line in Coconut source)
    "RecordWildCards",  #720 (line in Coconut source)
    "RecursiveDo",  #721 (line in Coconut source)
    "RegularPatterns",  #722 (line in Coconut source)
    "RelaxedPolyRec",  #723 (line in Coconut source)
    "RestrictedTypeSynonyms",  #724 (line in Coconut source)
    "RoleAnnotations",  #725 (line in Coconut source)
    "Safe",  #726 (line in Coconut source)
    "SafeImports",  #727 (line in Coconut source)
    "ScopedTypeVariables",  #728 (line in Coconut source)
    "StandaloneDeriving",  #729 (line in Coconut source)
    "Strict",  #730 (line in Coconut source)
    "StrictData",  #731 (line in Coconut source)
    "TemplateHaskell",  #732 (line in Coconut source)
    "toExtensionList",  #733 (line in Coconut source)
    "TransformListComp",  #734 (line in Coconut source)
    "Trustworthy",  #735 (line in Coconut source)
    "TupleSections",  #736 (line in Coconut source)
    "TypeApplications",  #737 (line in Coconut source)
    "TypeFamilies",  #738 (line in Coconut source)
    "TypeFamilyDependencies",  #739 (line in Coconut source)
    "TypeInType",  #740 (line in Coconut source)
    "TypeOperators",  #741 (line in Coconut source)
    "TypeSynonymInstances",  #742 (line in Coconut source)
    "UnboxedSums",  #743 (line in Coconut source)
    "UnboxedTuples",  #744 (line in Coconut source)
    "UndecidableInstances",  #745 (line in Coconut source)
    "UnicodeSyntax",  #746 (line in Coconut source)
    "UnknownExtension",  #747 (line in Coconut source)
    "UnknownLanguage",  #748 (line in Coconut source)
    "UnliftedFFITypes",  #749 (line in Coconut source)
    "ViewPatterns",  #750 (line in Coconut source)
    "XmlSyntax"]  #751 (line in Coconut source)
