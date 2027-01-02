#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2947991

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/ModuleRenaming.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.ModuleRenaming: which modules of a package to use, and as
what.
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

from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #8 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #8 (line in Coconut source)
from prelude.Distribution.ModuleName import ModuleName  #9 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #10 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #10 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #10 (line in Coconut source)
from prelude.Distribution.Parsec import lexemeParsec  #10 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #10 (line in Coconut source)
from prelude.Distribution.Pretty import commaSpaceSep  #17 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #17 (line in Coconut source)
from prelude.Text.Parsec import between  #18 (line in Coconut source)
from prelude.Text.Parsec import char  #18 (line in Coconut source)
from prelude.Text.Parsec import choice  #18 (line in Coconut source)
from prelude.Text.Parsec import option  #18 (line in Coconut source)
from prelude.Text.Parsec import optional  #18 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #18 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #18 (line in Coconut source)
from prelude.Text.Parsec import space  #18 (line in Coconut source)
from prelude.Text.Parsec import spaces  #18 (line in Coconut source)
from prelude.Text.Parsec import string  #18 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #18 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #31 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #31 (line in Coconut source)
from prelude.Text.PrettyPrint import empty  #31 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #31 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #31 (line in Coconut source)
from prelude.base.classes import pure  #32 (line in Coconut source)
from prelude.base.deriving import Ord  #33 (line in Coconut source)
from prelude.base.deriving import Read  #33 (line in Coconut source)
from prelude.base.deriving import deriving  #33 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #34 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #34 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)


@deriving(Ord, Read)  #38 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyModuleRenaming'))  #39 (line in Coconut source)
class _coconut_union_AnyModuleRenaming(_coconut.union_base):  #39 (line in Coconut source)
    """
    data ModuleRenaming = ModuleRenaming [(ModuleName, ModuleName)] | DefaultRenaming
        | HidingRenaming [ModuleName]
        deriving (Eq, Ord, Show, Read)
    """  #44 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ModuleRenaming], _coconut.typing.Type[DefaultRenaming], _coconut.typing.Type[HidingRenaming]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyModuleRenaming]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('ModuleRenaming', 'DefaultRenaming', 'HidingRenaming')  #39 (line in Coconut source)

    if TYPE_CHECKING:  #51 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        def __pretty__(self: AnyModuleRenaming) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
                if _coconut.isinstance(self, DefaultRenaming) or _coconut.isinstance(self, HidingRenaming) or _coconut.isinstance(self, ModuleRenaming):  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #51 (line in Coconut source)
            if _coconut.isinstance(self, DefaultRenaming):  #53 (line in Coconut source)
                return empty  #53 (line in Coconut source)
            if _coconut.isinstance(self, HidingRenaming):  #54 (line in Coconut source)
                hidden = self.hidden  #54 (line in Coconut source)
                return ((_coconut_op_U3c_U2b_U3e)(text("hiding"), parens(commaSpaceSep(hidden))))  #55 (line in Coconut source)
            if _coconut.isinstance(self, ModuleRenaming):  #57 (line in Coconut source)
                renamed = self.renamed  #57 (line in Coconut source)
                return parens(  #57 (line in Coconut source)
                    commaSpaceSep(starmap(_entry, renamed)))  #58 (line in Coconut source)

            raise _coconut.NotImplementedError  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #51 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, DefaultRenaming):  #53 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, DefaultRenaming, 'DefaultRenaming', 0)  #53 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)

                    return empty  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, HidingRenaming):  #54 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, HidingRenaming, 'HidingRenaming', 1)  #54 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_hidden = _coconut_match_temp_3[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    hidden = _coconut_match_set_name_hidden  #54 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))(text("hiding"), parens(commaSpaceSep(hidden)))  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, ModuleRenaming):  #57 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ModuleRenaming, 'ModuleRenaming', 1)  #57 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #57 (line in Coconut source)
                            _coconut_match_set_name_renamed = _coconut_match_temp_5[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    renamed = _coconut_match_set_name_renamed  #57 (line in Coconut source)

                    return _coconut_tail_call_of(parens)(  #57 (line in Coconut source)
                        commaSpaceSep(starmap(_entry, renamed)))  #58 (line in Coconut source)


            if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __parsec__() -> ParsecParser[AnyModuleRenaming]:  #62 (line in Coconut source)
        return _coconut_tail_call_of((bind))(askCabalSpecVersion, _parser)  #63 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)
class ModuleRenaming(_coconut_union_AnyModuleRenaming, _coconut.NamedTuple("ModuleRenaming", [("renamed", '_coconut.typing.Sequence[(_coconut.typing.Tuple[ModuleName, ModuleName])]')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('renamed',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        renamed: _coconut.typing.Sequence[(_coconut.typing.Tuple[ModuleName, ModuleName])]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (renamed,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('renamed',))  #46 (line in Coconut source)
class DefaultRenaming(_coconut_union_AnyModuleRenaming, _coconut.collections.namedtuple("DefaultRenaming", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class HidingRenaming(_coconut_union_AnyModuleRenaming, _coconut.NamedTuple("HidingRenaming", [("hidden", '_coconut.typing.Sequence[ModuleName]')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('hidden',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        hidden: _coconut.typing.Sequence[ModuleName]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hidden,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hidden',))  #48 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    AnyModuleRenaming: _coconut.typing.TypeAlias = ModuleRenaming | DefaultRenaming | HidingRenaming  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_AnyModuleRenaming.__union_variants__ = (ModuleRenaming, DefaultRenaming, HidingRenaming)  #39 (line in Coconut source)
    _coconut_union_AnyModuleRenaming.__union__ = _coconut_union_AnyModuleRenaming  #39 (line in Coconut source)
    AnyModuleRenaming = _coconut_union_AnyModuleRenaming  #39 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def _entry(original: ModuleName, new: ModuleName) -> Doc:  #67 (line in Coconut source)
    if original == new:  #69 (line in Coconut source)
        return _coconut_tail_call_of(pretty)(original)  #69 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))((_coconut_op_U3c_U2b_U3e)(pretty(original),  #68 (line in Coconut source)
        text("as")), pretty(new))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #67 (line in Coconut source)


_strict_space: ParsecParser[T.Any] = optional((_coconut_op_U2a_U3e)(  #74 (line in Coconut source)
    space,  #75 (line in Coconut source)
    unexpected("space after parenthesis, use cabal-version: 3.0 or higher")))  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

_comma = (_coconut_op_U2a_U3e)(char(","), spaces)  #79 (line in Coconut source)

_renamed: ParsecParser[(_coconut.typing.Tuple[ModuleName, ModuleName])] = (bind)(lexemeParsec(ModuleName),  #81 (line in Coconut source)
    (lambda original: option(  #82 (line in Coconut source)
        (original, original),  #83 (line in Coconut source)
        ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(string("as"), skipMany1(space)), lexemeParsec(ModuleName))).__fmap__(_coconut_partial((_coconut_comma_op)  #84 (line in Coconut source)
            , original)))))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _parser(csv: CabalSpecVersion) -> ParsecParser[AnyModuleRenaming]:  #91 (line in Coconut source)
    lax = csv >= CabalSpecV3_0()  #92 (line in Coconut source)
    opening = (_coconut_op_U2a_U3e)(char("("), (spaces if lax else _strict_space))  #93 (line in Coconut source)
    closing = (_coconut_op_U2a_U3e)(char(")"), spaces) if lax else char(")")  #94 (line in Coconut source)
    name = (lexemeParsec if lax else parsec)(ModuleName)  #95 (line in Coconut source)
    return _coconut_tail_call_of(choice)([((_coconut_op_U3c_U2a)(  #96 (line in Coconut source)
            between(opening, closing, sepBy(_renamed, _comma)), spaces)).__fmap__(  #98 (line in Coconut source)
                ModuleRenaming),  #99 (line in Coconut source)
            ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #101 (line in Coconut source)
                string("hiding"),  #102 (line in Coconut source)
                spaces),  #103 (line in Coconut source)
                between(opening, closing, sepBy(name, _comma)))).  #104 (line in Coconut source)
            __fmap__(HidingRenaming),  #105 (line in Coconut source)
            pure(defaultRenaming)])  #106 (line in Coconut source)


#: defaultRenaming :: ModuleRenaming
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser)  #91 (line in Coconut source)


defaultRenaming: AnyModuleRenaming = DefaultRenaming()  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


def isDefaultRenaming(renaming: AnyModuleRenaming) -> bool:  #115 (line in Coconut source)
    """
    isDefaultRenaming :: ModuleRenaming -> Bool
    """  #118 (line in Coconut source)
    return renaming == defaultRenaming  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDefaultRenaming)  #115 (line in Coconut source)


if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def interpModuleRenaming(renaming: AnyModuleRenaming, name: ModuleName) -> Maybe[ModuleName]:  #122 (line in Coconut source)
        """
    interpModuleRenaming :: ModuleRenaming -> ModuleName -> Maybe ModuleName
    -- what a module is called after it, if it can be used
    """  #122 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #122 (line in Coconut source)
            if _coconut.isinstance(renaming, DefaultRenaming) or _coconut.isinstance(renaming, ModuleRenaming) or _coconut.isinstance(renaming, HidingRenaming):  #122 (line in Coconut source)
                pass  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(renaming)  #122 (line in Coconut source)
        if _coconut.isinstance(renaming, DefaultRenaming):  #130 (line in Coconut source)
            return Just(name)  #130 (line in Coconut source)
        if _coconut.isinstance(renaming, ModuleRenaming):  #131 (line in Coconut source)
            renamed = renaming.renamed  #132 (line in Coconut source)
            return (Just(dict(renamed)[name]) if name in dict(renamed) else nothing)  #132 (line in Coconut source)
        if _coconut.isinstance(renaming, HidingRenaming):  #134 (line in Coconut source)
            hidden = renaming.hidden  #134 (line in Coconut source)
            return nothing if name in hidden else Just(name)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('1 renaming, name', {"renaming": 'AnyModuleRenaming', "name": 'ModuleName', "return": 'Maybe[ModuleName]'})  #122 (line in Coconut source)
    def interpModuleRenaming(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    interpModuleRenaming :: ModuleRenaming -> ModuleName -> Maybe ModuleName
    -- what a module is called after it, if it can be used
    """  #122 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, DefaultRenaming):  #130 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, DefaultRenaming, 'DefaultRenaming', 0)  #130 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7  #130 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                name = _coconut_match_set_name_name  #130 (line in Coconut source)

                return _coconut_tail_call_of(Just)(name)  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, ModuleRenaming):  #131 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, ModuleRenaming, 'ModuleRenaming', 1)  #131 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_10  #131 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_renamed = _coconut_match_temp_11[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                renamed = _coconut_match_set_name_renamed  #131 (line in Coconut source)
                name = _coconut_match_set_name_name  #131 (line in Coconut source)

                if name in dict(renamed):  #132 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(dict(renamed)[name])  #132 (line in Coconut source)
                return nothing  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, HidingRenaming):  #134 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, HidingRenaming, 'HidingRenaming', 1)  #134 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13  #134 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_hidden = _coconut_match_temp_14[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                hidden = _coconut_match_set_name_hidden  #134 (line in Coconut source)
                name = _coconut_match_set_name_name  #134 (line in Coconut source)

                if name in hidden:  #134 (line in Coconut source)
                    return nothing  #134 (line in Coconut source)
                return _coconut_tail_call_of(Just)(name)  #134 (line in Coconut source)



        if _coconut_match_check_1 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def interpModuleRenaming', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




__all__ = [  #137 (line in Coconut source)
    "AnyModuleRenaming",  #138 (line in Coconut source)
    "defaultRenaming",  #139 (line in Coconut source)
    "DefaultRenaming",  #140 (line in Coconut source)
    "HidingRenaming",  #141 (line in Coconut source)
    "interpModuleRenaming",  #142 (line in Coconut source)
    "isDefaultRenaming",  #143 (line in Coconut source)
    "ModuleRenaming"]  #144 (line in Coconut source)
