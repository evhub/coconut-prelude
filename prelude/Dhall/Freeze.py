#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14cef131

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Dhall/Freeze.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Freeze (the dhall package): expressions whose imports have their hashes,
so that what they import can't change.

    freezeExpression(exprFromText("(input)", "https://…/map.dhall").x)     # an IO of https://…/map.dhall sha256:…
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.Dhall.Eval import alphaNormalize  #10 (line in Coconut source)
from prelude.Dhall.Eval import normalize  #10 (line in Coconut source)
from prelude.Dhall.Import import cacheExpression  #11 (line in Coconut source)
from prelude.Dhall.Import import loadWith  #11 (line in Coconut source)
from prelude.Dhall.Import import Status  #11 (line in Coconut source)
from prelude.Dhall.Import import statusAt  #11 (line in Coconut source)
from prelude.Dhall.Syntax import Embed  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Import  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Missing  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #12 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  #12 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  #12 (line in Coconut source)
from prelude.Dhall.Syntax import shallowDenote  #12 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #15 (line in Coconut source)


class _coconut_union_Scope(_coconut.union_base):  #18 (line in Coconut source)
    """
    data Scope = OnlyRemoteImports | AllImports
    -- which imports to freeze
    """  #22 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OnlyRemoteImports], _coconut.typing.Type[AllImports]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Scope]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('OnlyRemoteImports', 'AllImports')  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Scope = _coconut.class_named(_coconut_py_str('Scope'))(_coconut_union_Scope)  #18 (line in Coconut source)
class OnlyRemoteImports(_coconut_union_Scope, _coconut.collections.namedtuple("OnlyRemoteImports", ()), _coconut.union_variant):  #23 (line in Coconut source)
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

class AllImports(_coconut_union_Scope, _coconut.collections.namedtuple("AllImports", ()), _coconut.union_variant):  #24 (line in Coconut source)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    Scope: _coconut.typing.TypeAlias = OnlyRemoteImports | AllImports  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Scope.__union_variants__ = (OnlyRemoteImports, AllImports)  #18 (line in Coconut source)
    _coconut_union_Scope.__union__ = _coconut_union_Scope  #18 (line in Coconut source)
    Scope = _coconut_union_Scope  #18 (line in Coconut source)

class _coconut_union_Intent(_coconut.union_base):  #27 (line in Coconut source)
    """
    data Intent = Secure | Cache
    -- whether an import whose hash is wrong is an error, or only isn't found in
    --  the cache (so that it can change, and is fast if it hasn't)
    """  #32 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Secure], _coconut.typing.Type[Cache]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Intent]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Secure', 'Cache')  #27 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Intent = _coconut.class_named(_coconut_py_str('Intent'))(_coconut_union_Intent)  #27 (line in Coconut source)
class Secure(_coconut_union_Intent, _coconut.collections.namedtuple("Secure", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Cache(_coconut_union_Intent, _coconut.collections.namedtuple("Cache", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)



if TYPE_CHECKING:  #27 (line in Coconut source)
    Intent: _coconut.typing.TypeAlias = Secure | Cache  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_Intent.__union_variants__ = (Secure, Cache)  #27 (line in Coconut source)
    _coconut_union_Intent.__union__ = _coconut_union_Intent  #27 (line in Coconut source)
    Intent = _coconut_union_Intent  #27 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def freezeImport(import_: Import, status: _coconut.typing.Optional[Status]=None) -> IO[Import]:  #37 (line in Coconut source)
    """
    freezeImport :: FilePath -> Import -> IO Import
    -- an import with the hash of what it is now (which is put in the cache)
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _frozen((statusAt(".") if status is None else status), import_))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeImport)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def freezeRemoteImport(import_: Import, status: _coconut.typing.Optional[Status]=None) -> IO[Import]:  #45 (line in Coconut source)
    """
    freezeRemoteImport :: FilePath -> Import -> IO Import
    -- the same, if it's from the web
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _frozen_in(OnlyRemoteImports(), (statusAt(".") if status is None else status), import_))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeRemoteImport)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def freezeExpression(  #53 (line in Coconut source)
    e: Expr,  #54 (line in Coconut source)
    scope: Scope=OnlyRemoteImports(),  #55 (line in Coconut source)
    intent: Intent=Secure(),  #56 (line in Coconut source)
    status: _coconut.typing.Optional[Status]=None  #57 (line in Coconut source)
    ) -> IO[Expr]:  #58 (line in Coconut source)
    """
    freezeExpression :: FilePath -> Scope -> Intent -> Expr s Import -> IO (Expr s Import)
    -- an expression whose imports have hashes. The status says where they're
    --  from, as statusAt(directory) does.
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #64 (line in Coconut source)
        lambda: _within(  #65 (line in Coconut source)
            _secured if intent == Secure() else _cached,  #66 (line in Coconut source)
            _coconut_partial(_frozen_in, scope, (statusAt(".") if status is None else status)),  #67 (line in Coconut source)
            e))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeExpression)  #53 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _frozen(status: Status, import_: Import) -> Import:  #73 (line in Coconut source)
    e = unIO(loadWith(status, Embed(import_._replace(hash=None))))  #74 (line in Coconut source)
    _coconut_case_match_to_0 = typeOf(e)  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #76 (line in Coconut source)
        err = _coconut.unmatched  #76 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #76 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #76 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #76 (line in Coconut source)
            _coconut_case_match_check_0 = True  #76 (line in Coconut source)
    if _coconut_case_match_check_0:  #76 (line in Coconut source)
        err = _coconut_match_set_name_err  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
        raise err  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        return _coconut_tail_call_of(import_._replace)(hash=cacheExpression(alphaNormalize(normalize(e))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frozen)  #73 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def _frozen_in(scope: Scope, status: Status, import_: Import) -> Import:  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(import_, _coconut.unhandled_data_type(Import, 3)[0] or Import):  #82 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Import)(import_))[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Missing, 0)[0] or Missing):  #82 (line in Coconut source)
                    pass  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #82 (line in Coconut source)
                    if _coconut.isinstance(scope, OnlyRemoteImports) or _coconut.isinstance(scope, AllImports):  #82 (line in Coconut source)
                        pass  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        _coconut.match_must_be_total(scope)  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_unhandled(import_)  #82 (line in Coconut source)
                if _coconut.isinstance(scope, OnlyRemoteImports) or _coconut.isinstance(scope, AllImports):  #82 (line in Coconut source)
                    pass  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut.match_must_be_total(scope)  #82 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Import, 'Import', 3)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Missing, _coconut.typing.cast(Missing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.isinstance(import_, Import) and _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Import)(import_))[0]  #84 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #84 (line in Coconut source)
            _coconut_case_import__0 = import_  #84 (line in Coconut source)
            return _coconut_case_import__0  #84 (line in Coconut source)
        if _coconut.isinstance(scope, OnlyRemoteImports):  #85 (line in Coconut source)
            _coconut_case_import__1 = _coconut_sentinel  #85 (line in Coconut source)
            return (_frozen(status, _coconut_case_import__1) if (isinstance)(_coconut_case_import__1.type, Remote) else _coconut_case_import__1)  #86 (line in Coconut source)
        if _coconut.isinstance(scope, AllImports):  #88 (line in Coconut source)
            _coconut_case_import__2 = _coconut_sentinel  #88 (line in Coconut source)
            return _frozen(status, _coconut_case_import__2)  #88 (line in Coconut source)


        # How an import is written, without a hash that's wrong being an error or with one:


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('1 scope, status, import_', {"scope": 'Scope', "status": 'Status', "import_": 'Import', "return": 'Import'})  #82 (line in Coconut source)
    def _frozen_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("import_" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("import_")  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import)):  #84 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_1  #84 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Import, 'Import', 3)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #84 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #84 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Missing if TYPE_CHECKING or _coconut_type(Missing) is _coconut_type else _coconut_checkable(Missing)):  #84 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #84 (line in Coconut source)
                                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                    _coconut_match_check_0 = True  #84 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #84 (line in Coconut source)
                                _coconut_match_check_0 = None  #84 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_3, Missing, 'Missing', 0, ())  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Import, 'Import', 3, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #84 (line in Coconut source)

                return import_  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("import_" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #85 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("import_")  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, OnlyRemoteImports):  #85 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is OnlyRemoteImports and _coconut.len(_coconut_match_temp_5) == 0 else _coconut_match_data_fields(_coconut_match_temp_5, OnlyRemoteImports, 'OnlyRemoteImports', 0)  #85 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_6  #85 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_7  #85 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                status = _coconut_match_set_name_status  #85 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #85 (line in Coconut source)

                if (isinstance)(import_.type, Remote):  #86 (line in Coconut source)
                    return _coconut_tail_call_of(_frozen)(status, import_)  #86 (line in Coconut source)
                return import_  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("import_" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #88 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("import_")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, AllImports):  #88 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is AllImports and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, AllImports, 'AllImports', 0)  #88 (line in Coconut source)
                    _coconut_match_set_name_status = _coconut_match_temp_10  #88 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_11  #88 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                status = _coconut_match_set_name_status  #88 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #88 (line in Coconut source)

                return _coconut_tail_call_of(_frozen)(status, import_)  #88 (line in Coconut source)






        if not _coconut_match_check_0:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _frozen_in', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #82 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    Freezer = _coconut.TypeAliasType("Freezer", '_coconut.typing.Callable[[Import], Import]')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    Freezer = _coconut_type_alias('Freezer', '_coconut.typing.Callable[[Import], Import]', _coconut.globals())  #94 (line in Coconut source)



if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _within(func: _coconut.typing.Callable[[Freezer, _coconut.typing.Optional[Import], Import], Expr], freeze: Freezer, e: Expr) -> Expr:  #97 (line in Coconut source)
        """An expression with a function done to each import, or alternative of two imports."""  #97 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut.isinstance(e, Embed):  #100 (line in Coconut source)
            import_ = _coconut.data_fields_tuple(_coconut.fields_of(Embed)(e))[0]  #100 (line in Coconut source)
            return func(freeze, None, import_)  #100 (line in Coconut source)
        if _coconut.isinstance(e, Op) and _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[0]  #101 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #101 (line in Coconut source)
            left = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[1]  #101 (line in Coconut source)
            right = _coconut.data_fields_tuple(_coconut.fields_of(Op)(e))[2]  #101 (line in Coconut source)
            _coconut_case_e_0 = e  #101 (line in Coconut source)
            _coconut_case_match_to_1 = (shallowDenote(left), shallowDenote(right))  #102 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #103 (line in Coconut source)
                _coconut_match_set_name_first = _coconut.unmatched  #103 (line in Coconut source)
                _coconut_match_set_name_hash_ = _coconut.unmatched  #103 (line in Coconut source)
                _coconut_match_set_name_second = _coconut.unmatched  #103 (line in Coconut source)
                first = _coconut.unmatched  #103 (line in Coconut source)
                hash_ = _coconut.unmatched  #103 (line in Coconut source)
                second = _coconut.unmatched  #103 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #103 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_1[0]  #103 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_1[1]  #103 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, Embed if TYPE_CHECKING or _coconut_type(Embed) is _coconut_type else _coconut_checkable(Embed))) and (_coconut.isinstance(_coconut_match_temp_14, Embed if TYPE_CHECKING or _coconut_type(Embed) is _coconut_type else _coconut_checkable(Embed))):  #103 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #103 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_16[0]  #103 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16[0]  #103 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_17, Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import))) and (_coconut.isinstance(_coconut_match_temp_18, Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import))):  #103 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Import, 'Import', 3)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Import, 'Import', 3)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[1] is None):  #103 (line in Coconut source)
                                _coconut_match_set_name_hash_ = _coconut_match_temp_19[1]  #103 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_case_match_check_1:  #103 (line in Coconut source)
                first = _coconut_match_set_name_first  #103 (line in Coconut source)
                hash_ = _coconut_match_set_name_hash_  #103 (line in Coconut source)
                second = _coconut_match_set_name_second  #103 (line in Coconut source)
            if _coconut_case_match_check_1 and not (hash_ is not None):  #103 (line in Coconut source)
                _coconut_case_match_check_1 = False  #103 (line in Coconut source)

            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #103 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Embed(Import(_, hash_, _) as first), Embed(Import(_, None, _) as second))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    assert (_coconut.isinstance(first, Import))  #103 (line in Coconut source)
                    assert (_coconut.isinstance(second, Import))  #103 (line in Coconut source)
                    assert hash_ is not None  #103 (line in Coconut source)
                return (func(freeze, first, second))  #104 (line in Coconut source)
            return overSubExpressions(_coconut_partial(_within, func, freeze), _coconut_case_e_0)  #106 (line in Coconut source)
        _coconut_case_e_1 = _coconut_sentinel  #107 (line in Coconut source)
        return overSubExpressions(_coconut_partial(_within, func, freeze), _coconut_case_e_1)  #107 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 func, freeze, e', {"func": '_coconut.typing.Callable[[Freezer, _coconut.typing.Optional[Import], Import], Expr]', "freeze": 'Freezer', "e": 'Expr', "return": 'Expr'})  #97 (line in Coconut source)
    def _within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """An expression with a function done to each import, or alternative of two imports."""  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("freeze" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_set_name_freeze = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Embed if TYPE_CHECKING or _coconut_type(Embed) is _coconut_type else _coconut_checkable(Embed)):  #100 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_import_ = _coconut_match_temp_22[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #100 (line in Coconut source)
                        _coconut_match_check_1 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Embed, 'Embed', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                func = _coconut_match_set_name_func  #100 (line in Coconut source)
                freeze = _coconut_match_set_name_freeze  #100 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #100 (line in Coconut source)

                return _coconut_tail_call_of(func)(freeze, None, import_)  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("freeze" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #101 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("freeze")  #101 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Op if TYPE_CHECKING or _coconut_type(Op) is _coconut_type else _coconut_checkable(Op)):  #101 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_23  #101 (line in Coconut source)
                    _coconut_match_set_name_freeze = _coconut_match_temp_24  #101 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_25  #101 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Op, 'Op', 3)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_26[0] == "?"):  #101 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_26[1]  #101 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_26[2]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #101 (line in Coconut source)
                        _coconut_match_check_1 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, Op, 'Op', 3, ())  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                func = _coconut_match_set_name_func  #101 (line in Coconut source)
                freeze = _coconut_match_set_name_freeze  #101 (line in Coconut source)
                e = _coconut_match_set_name_e  #101 (line in Coconut source)
                left = _coconut_match_set_name_left  #101 (line in Coconut source)
                right = _coconut_match_set_name_right  #101 (line in Coconut source)

                _coconut_case_match_to_1 = (shallowDenote(left), shallowDenote(right))  #102 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #103 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut.unmatched  #103 (line in Coconut source)
                    _coconut_match_set_name_hash_ = _coconut.unmatched  #103 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut.unmatched  #103 (line in Coconut source)
                    first = _coconut.unmatched  #103 (line in Coconut source)
                    hash_ = _coconut.unmatched  #103 (line in Coconut source)
                    second = _coconut.unmatched  #103 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #103 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_case_match_to_1[0]  #103 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_case_match_to_1[1]  #103 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_13, Embed if TYPE_CHECKING or _coconut_type(Embed) is _coconut_type else _coconut_checkable(Embed))) and (_coconut.isinstance(_coconut_match_temp_14, Embed if TYPE_CHECKING or _coconut_type(Embed) is _coconut_type else _coconut_checkable(Embed))):  #103 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Embed, 'Embed', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #103 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_match_temp_16[0]  #103 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_16[0]  #103 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_17, Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import))) and (_coconut.isinstance(_coconut_match_temp_18, Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import))):  #103 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Import, 'Import', 3)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Import, 'Import', 3)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                                if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[1] is None):  #103 (line in Coconut source)
                                    _coconut_match_set_name_hash_ = _coconut_match_temp_19[1]  #103 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_case_match_check_1:  #103 (line in Coconut source)
                    first = _coconut_match_set_name_first  #103 (line in Coconut source)
                    hash_ = _coconut_match_set_name_hash_  #103 (line in Coconut source)
                    second = _coconut_match_set_name_second  #103 (line in Coconut source)
                if _coconut_case_match_check_1 and not (hash_ is not None):  #103 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #103 (line in Coconut source)

                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #103 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Embed(Import(_, hash_, _) as first), Embed(Import(_, None, _) as second))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #103 (line in Coconut source)
                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        assert (_coconut.isinstance(first, Import))  #103 (line in Coconut source)
                        assert (_coconut.isinstance(second, Import))  #103 (line in Coconut source)
                        assert hash_ is not None  #103 (line in Coconut source)
                    return _coconut_tail_call_of(func)(freeze, first, second)  #104 (line in Coconut source)
                return _coconut_tail_call_of(overSubExpressions)(_coconut_partial(_within, func, freeze), e)  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("freeze" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #107 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("freeze")  #107 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #107 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_27  #107 (line in Coconut source)
                _coconut_match_set_name_freeze = _coconut_match_temp_28  #107 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_29  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                func = _coconut_match_set_name_func  #107 (line in Coconut source)
                freeze = _coconut_match_set_name_freeze  #107 (line in Coconut source)
                e = _coconut_match_set_name_e  #107 (line in Coconut source)

                return _coconut_tail_call_of(overSubExpressions)(_coconut_partial(_within, func, freeze), e)  #107 (line in Coconut source)



        if not _coconut_match_check_1:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _within', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #97 (line in Coconut source)




if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _secured(freeze: Freezer, first: _coconut.typing.Optional[Import], import_: Import) -> Expr:  #110 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Import, 'Import', 3)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Missing, _coconut.typing.cast(Missing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.isinstance(first, Import) and _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Import)(first))[0]  #114 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #114 (line in Coconut source)
            hash_ = _coconut.data_fields_tuple(_coconut.fields_of(Import)(first))[1]  #114 (line in Coconut source)
            return Embed(freeze(import_._replace(hash=hash_)))  #116 (line in Coconut source)
        if first is None:  #117 (line in Coconut source)
            return Embed(freeze(import_))  #117 (line in Coconut source)
        _coconut_case_first_0 = _coconut_sentinel  #118 (line in Coconut source)
        _coconut_where_left_0, _coconut_where_right_0 = freeze(_coconut_case_first_0), freeze(import_)  #120 (line in Coconut source)


        return Embed(_coconut_where_left_0) if _coconut_where_left_0 == _coconut_where_right_0 else Op("?", Embed(_coconut_where_left_0), Embed(_coconut_where_right_0))  #119 (line in Coconut source)

else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 freeze, first, import_', {"freeze": 'Freezer', "first": '_coconut.typing.Optional[Import]', "import_": 'Import', "return": 'Expr'})  #110 (line in Coconut source)
    def _secured(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("freeze" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("import_" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_set_name_freeze = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #112 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("import_")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30,  #112 (line in Coconut source)
                    Import if TYPE_CHECKING or _coconut_type(Import) is _coconut_type else _coconut_checkable(Import)):  #114 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Import, 'Import', 3)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_31  #112 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #112 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32[0]  #112 (line in Coconut source)
                        _coconut_match_set_name_hash_ = _coconut_match_temp_32[1]  #112 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, Missing if TYPE_CHECKING or _coconut_type(Missing) is _coconut_type else _coconut_checkable(Missing)):  #112 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Missing, 'Missing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #112 (line in Coconut source)
                                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                    _coconut_match_check_2 = True  #112 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #112 (line in Coconut source)
                                _coconut_match_check_2 = None  #112 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_33, Missing, 'Missing', 0, ())  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #112 (line in Coconut source)
                        _coconut_match_check_2 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, Import, 'Import', 3, ())  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                freeze = _coconut_match_set_name_freeze  #112 (line in Coconut source)
                hash_ = _coconut_match_set_name_hash_  #112 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #112 (line in Coconut source)

                return _coconut_tail_call_of(Embed)(freeze(import_._replace(hash=hash_)))  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("freeze" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("import_" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                if _coconut_match_args[1] is None:  #117 (line in Coconut source)
                    _coconut_match_set_name_freeze = _coconut_match_args[0]  #117 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("import_")  #117 (line in Coconut source)
                    _coconut_match_set_name_import_ = _coconut_match_temp_35  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                freeze = _coconut_match_set_name_freeze  #117 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #117 (line in Coconut source)

                return _coconut_tail_call_of(Embed)(freeze(import_))  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("freeze" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("import_" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("freeze")  #118 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #118 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("import_")  #118 (line in Coconut source)
                _coconut_match_set_name_freeze = _coconut_match_temp_36  #118 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_temp_37  #118 (line in Coconut source)
                _coconut_match_set_name_import_ = _coconut_match_temp_38  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                freeze = _coconut_match_set_name_freeze  #118 (line in Coconut source)
                first = _coconut_match_set_name_first  #118 (line in Coconut source)
                import_ = _coconut_match_set_name_import_  #118 (line in Coconut source)

                _coconut_where_left_0, _coconut_where_right_0 = freeze(first), freeze(import_)  #120 (line in Coconut source)


                if _coconut_where_left_0 == _coconut_where_right_0:  #119 (line in Coconut source)
                    return _coconut_tail_call_of(Embed)(_coconut_where_left_0)  #119 (line in Coconut source)
                return _coconut_tail_call_of(Op)("?", Embed(_coconut_where_left_0), Embed(_coconut_where_right_0))  #119 (line in Coconut source)


        if not _coconut_match_check_2:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _secured', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #110 (line in Coconut source)




@_coconut_tco  #123 (line in Coconut source)
def _cached(freeze: Freezer, first: _coconut.typing.Optional[Import], import_: Import) -> Expr:  #123 (line in Coconut source)
    _coconut_where_frozen_0 = freeze(import_ if first is None else import_._replace(hash=first.hash))  #131 (line in Coconut source)


    if _coconut_where_frozen_0.hash is None or import_.type == Missing():  #124 (line in Coconut source)
        return _coconut_tail_call_of(Embed)(import_)  #124 (line in Coconut source)
    return _coconut_tail_call_of(Op)(  #125 (line in Coconut source)
            "?",  #126 (line in Coconut source)
            Embed(_coconut_where_frozen_0._replace(type=Missing())),  #127 (line in Coconut source)
            Embed(import_._replace(hash=None)))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached)  #123 (line in Coconut source)


__all__ = [  #134 (line in Coconut source)
    "Scope",  #135 (line in Coconut source)
    "OnlyRemoteImports",  #136 (line in Coconut source)
    "AllImports",  #137 (line in Coconut source)
    "Intent",  #138 (line in Coconut source)
    "Secure",  #139 (line in Coconut source)
    "Cache",  #140 (line in Coconut source)
    "freezeImport",  #141 (line in Coconut source)
    "freezeRemoteImport",  #142 (line in Coconut source)
    "freezeExpression",  #143 (line in Coconut source)
    "Freezer"]  #144 (line in Coconut source)
