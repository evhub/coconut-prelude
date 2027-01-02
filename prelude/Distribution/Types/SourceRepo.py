#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6eb9be30

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/SourceRepo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.SourceRepo: where a package's source is kept.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Distribution.Parsec import ParsecParser  #7 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #7 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #8 (line in Coconut source)
from prelude.Text.Parsec import _matching  #9 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #9 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #10 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #10 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)

_identifier: ParsecParser[str] = _matching(r"[\w-]+")  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


@deriving(Ord, Read)  #19 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RepoKind'))  #20 (line in Coconut source)
class _coconut_union_RepoKind(_coconut.union_base):  #20 (line in Coconut source)
    """
    data RepoKind = RepoHead | RepoThis | RepoKindUnknown String
        deriving (Eq, Ord, Show, Read)
    -- the newest source, or that of this version
    """  #25 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RepoHead], _coconut.typing.Type[RepoThis], _coconut.typing.Type[RepoKindUnknown]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RepoKind]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('RepoHead', 'RepoThis', 'RepoKindUnknown')  #20 (line in Coconut source)

    if TYPE_CHECKING:  #32 (line in Coconut source)
        @_coconut_tco  #32 (line in Coconut source)
        def __pretty__(self: RepoKind) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
                if _coconut.isinstance(self, RepoHead) or _coconut.isinstance(self, RepoThis) or _coconut.isinstance(self, RepoKindUnknown):  #32 (line in Coconut source)
                    pass  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #32 (line in Coconut source)
            if _coconut.isinstance(self, RepoHead):  #34 (line in Coconut source)
                return text("head")  #34 (line in Coconut source)
            if _coconut.isinstance(self, RepoThis):  #35 (line in Coconut source)
                return text("this")  #35 (line in Coconut source)
            if _coconut.isinstance(self, RepoKindUnknown):  #36 (line in Coconut source)
                name = self.name  #36 (line in Coconut source)
                return text(name)  #36 (line in Coconut source)

            raise _coconut.NotImplementedError  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        @_coconut_tco  #32 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #32 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, RepoHead):  #34 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, RepoHead, 'RepoHead', 0)  #34 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)

                    return _coconut_tail_call_of(text)("head")  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, RepoThis):  #35 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, RepoThis, 'RepoThis', 0)  #35 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)

                    return _coconut_tail_call_of(text)("this")  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, RepoKindUnknown):  #36 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, RepoKindUnknown, 'RepoKindUnknown', 1)  #36 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    name = _coconut_match_set_name_name  #36 (line in Coconut source)

                    return _coconut_tail_call_of(text)(name)  #36 (line in Coconut source)


            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __parsec__() -> ParsecParser[RepoKind]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(_identifier.__fmap__)(  #39 (line in Coconut source)
            classifyRepoKind)  #40 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #20 (line in Coconut source)
class RepoHead(_coconut_union_RepoKind, _coconut.collections.namedtuple("RepoHead", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class RepoThis(_coconut_union_RepoKind, _coconut.collections.namedtuple("RepoThis", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class RepoKindUnknown(_coconut_union_RepoKind, _coconut.NamedTuple("RepoKindUnknown", [("name", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        name: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #29 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    RepoKind: _coconut.typing.TypeAlias = RepoHead | RepoThis | RepoKindUnknown  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_RepoKind.__union_variants__ = (RepoHead, RepoThis, RepoKindUnknown)  #20 (line in Coconut source)
    _coconut_union_RepoKind.__union__ = _coconut_union_RepoKind  #20 (line in Coconut source)
    RepoKind = _coconut_union_RepoKind  #20 (line in Coconut source)

def classifyRepoKind(name: str) -> RepoKind:  #44 (line in Coconut source)
    """
    classifyRepoKind :: String -> RepoKind
    """  #47 (line in Coconut source)
    return (  #48 (line in Coconut source)
        (RepoKindUnknown(name) if  #50 (line in Coconut source)
        (__coconut_none_coalesce_0__ := {"head": RepoHead(), "this": RepoThis()}.get(name.lower())) is None else __coconut_none_coalesce_0__))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyRepoKind)  #44 (line in Coconut source)


@deriving(Ord, Read)  #54 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('KnownRepoType'))  #55 (line in Coconut source)
class _coconut_union_KnownRepoType(_coconut.union_base):  #55 (line in Coconut source)
    """
    data KnownRepoType = Darcs | Git | SVN | CVS | Mercurial | GnuArch | Bazaar
        | Monotone | Pijul
        deriving (Eq, Ord, Show, Read, Enum, Bounded)
    """  #60 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Darcs], _coconut.typing.Type[Git], _coconut.typing.Type[SVN], _coconut.typing.Type[CVS], _coconut.typing.Type[Mercurial], _coconut.typing.Type[GnuArch], _coconut.typing.Type[Bazaar], _coconut.typing.Type[Monotone], _coconut.typing.Type[Pijul]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KnownRepoType]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('Darcs', 'Git', 'SVN', 'CVS', 'Mercurial', 'GnuArch', 'Bazaar', 'Monotone', 'Pijul')  #55 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def __pretty__(self: KnownRepoType) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call_of(text)(show(self).lower())  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def __parsec__() -> ParsecParser[KnownRepoType]:  #76 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_identifier,  #77 (line in Coconut source)
            (lambda name: pure(_KNOWN[name])  #78 (line in Coconut source)
            if name in _KNOWN  #79 (line in Coconut source)
            else unexpected(f"Could not parse KnownRepoType from {name}")))  #80 (line in Coconut source)


    #: knownRepoTypes :: [KnownRepoType]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)
class Darcs(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("Darcs", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class Git(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("Git", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class SVN(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("SVN", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)

class CVS(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("CVS", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

class Mercurial(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("Mercurial", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

class GnuArch(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("GnuArch", ()), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)

class Bazaar(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("Bazaar", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

class Monotone(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("Monotone", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class Pijul(_coconut_union_KnownRepoType, _coconut.collections.namedtuple("Pijul", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    KnownRepoType: _coconut.typing.TypeAlias = Darcs | Git | SVN | CVS | Mercurial | GnuArch | Bazaar | Monotone | Pijul  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_KnownRepoType.__union_variants__ = (Darcs, Git, SVN, CVS, Mercurial, GnuArch, Bazaar, Monotone, Pijul)  #55 (line in Coconut source)
    _coconut_union_KnownRepoType.__union__ = _coconut_union_KnownRepoType  #55 (line in Coconut source)
    KnownRepoType = _coconut_union_KnownRepoType  #55 (line in Coconut source)

knownRepoTypes: _coconut.typing.Sequence[KnownRepoType] = [  #85 (line in Coconut source)
    Darcs(),  #86 (line in Coconut source)
    Git(),  #87 (line in Coconut source)
    SVN(),  #88 (line in Coconut source)
    CVS(),  #89 (line in Coconut source)
    Mercurial(),  #90 (line in Coconut source)
    GnuArch(),  #91 (line in Coconut source)
    Bazaar(),  #92 (line in Coconut source)
    Monotone(),  #93 (line in Coconut source)
    Pijul()]  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

_KNOWN: T.Dict[str, KnownRepoType] = {  #97 (line in Coconut source)
    **{show(known).lower(): known for known in knownRepoTypes},  #98 (line in Coconut source)
    "bzr": Bazaar(),  #99 (line in Coconut source)
    "hg": Mercurial(),  #100 (line in Coconut source)
    "arch": GnuArch()}  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


@deriving(Ord, Read)  #105 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RepoType'))  #106 (line in Coconut source)
class _coconut_union_RepoType(_coconut.union_base):  #106 (line in Coconut source)
    """
    data RepoType = KnownRepoType KnownRepoType | OtherRepoType String
        deriving (Eq, Ord, Show, Read)
    """  #110 (line in Coconut source)

    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[KnownRepoType_], _coconut.typing.Type[OtherRepoType]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RepoType]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('KnownRepoType_', 'OtherRepoType')  #106 (line in Coconut source)

    if TYPE_CHECKING:  #116 (line in Coconut source)
        @_coconut_tco  #116 (line in Coconut source)
        def __pretty__(self: RepoType) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #116 (line in Coconut source)
                if _coconut.isinstance(self, KnownRepoType_) or _coconut.isinstance(self, OtherRepoType):  #116 (line in Coconut source)
                    pass  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #116 (line in Coconut source)
            if _coconut.isinstance(self, KnownRepoType_):  #118 (line in Coconut source)
                known = self.known  #118 (line in Coconut source)
                return pretty(known)  #118 (line in Coconut source)
            if _coconut.isinstance(self, OtherRepoType):  #119 (line in Coconut source)
                name = self.name  #119 (line in Coconut source)
                return text(name)  #119 (line in Coconut source)

            raise _coconut.NotImplementedError  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        @_coconut_tco  #116 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #116 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #116 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #116 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
            if not _coconut_match_check_1:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, KnownRepoType_):  #118 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, KnownRepoType_, 'KnownRepoType_', 1)  #118 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_known = _coconut_match_temp_7[0]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)
                    known = _coconut_match_set_name_known  #118 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(known)  #118 (line in Coconut source)

            if not _coconut_match_check_1:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, OtherRepoType):  #119 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, OtherRepoType, 'OtherRepoType', 1)  #119 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_9[0]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_1 = True  #119 (line in Coconut source)
                if _coconut_match_check_1:  #119 (line in Coconut source)
                    name = _coconut_match_set_name_name  #119 (line in Coconut source)

                    return _coconut_tail_call_of(text)(name)  #119 (line in Coconut source)


            if _coconut_match_check_1 is False:  #116 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __parsec__() -> ParsecParser[RepoType]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_identifier.__fmap__)(  #122 (line in Coconut source)
            classifyRepoType)  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #106 (line in Coconut source)
class KnownRepoType_(_coconut_union_RepoType, _coconut.NamedTuple("KnownRepoType_", [("known", 'KnownRepoType')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('known',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        known: KnownRepoType  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (known,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('known',))  #112 (line in Coconut source)
class OtherRepoType(_coconut_union_RepoType, _coconut.NamedTuple("OtherRepoType", [("name", 'str')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('name',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        name: str  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #113 (line in Coconut source)

if TYPE_CHECKING:  #106 (line in Coconut source)
    RepoType: _coconut.typing.TypeAlias = KnownRepoType_ | OtherRepoType  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_RepoType.__union_variants__ = (KnownRepoType_, OtherRepoType)  #106 (line in Coconut source)
    _coconut_union_RepoType.__union__ = _coconut_union_RepoType  #106 (line in Coconut source)
    RepoType = _coconut_union_RepoType  #106 (line in Coconut source)

def classifyRepoType(name: str) -> RepoType:  #127 (line in Coconut source)
    """
    classifyRepoType :: String -> RepoType
    """  #130 (line in Coconut source)
    return (  #131 (line in Coconut source)
        KnownRepoType_(_KNOWN[name.lower()])  #132 (line in Coconut source)
        if name.lower() in _KNOWN  #133 (line in Coconut source)
        else OtherRepoType(name))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyRepoType)  #127 (line in Coconut source)


@deriving(Ord, Read)  #138 (line in Coconut source)
class SourceRepo(_coconut.NamedTuple("SourceRepo", [("repoKind", 'RepoKind'), ("repoType", 'Maybe[RepoType]'), ("repoLocation", 'Maybe[str]'), ("repoModule", 'Maybe[str]'), ("repoBranch", 'Maybe[str]'), ("repoTag", 'Maybe[str]'), ("repoSubdir", 'Maybe[str]')])):  #139 (line in Coconut source)
    """
    data SourceRepo = SourceRepo
        { repoKind :: RepoKind, repoType :: Maybe RepoType
        , repoLocation, repoModule, repoBranch, repoTag :: Maybe String
        , repoSubdir :: Maybe FilePath }
        deriving (Eq, Ord, Show, Read)
    """  #154 (line in Coconut source)

    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('repoKind', 'repoType', 'repoLocation', 'repoModule', 'repoBranch', 'repoTag', 'repoSubdir')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        repoKind: RepoKind  #139 (line in Coconut source)
        repoType: Maybe[RepoType]  #139 (line in Coconut source)
        repoLocation: Maybe[str]  #139 (line in Coconut source)
        repoModule: Maybe[str]  #139 (line in Coconut source)
        repoBranch: Maybe[str]  #139 (line in Coconut source)
        repoTag: Maybe[str]  #139 (line in Coconut source)
        repoSubdir: Maybe[str]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (repoKind, repoType, repoLocation, repoModule, repoBranch, repoTag, repoSubdir,) = _coconut.data_field_getters(7)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    def __new__(cls,  #139 (line in Coconut source)
        repoKind: RepoKind,  #140 (line in Coconut source)
        repoType: Maybe[RepoType]=nothing,  #141 (line in Coconut source)
        repoLocation: Maybe[str]=nothing,  #142 (line in Coconut source)
        repoModule: Maybe[str]=nothing,  #143 (line in Coconut source)
        repoBranch: Maybe[str]=nothing,  #144 (line in Coconut source)
        repoTag: Maybe[str]=nothing,  #145 (line in Coconut source)
        repoSubdir: Maybe[str]=nothing):  #146 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (repoKind, repoType, repoLocation, repoModule, repoBranch, repoTag, repoSubdir))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5]}  #139 (line in Coconut source)
        _field_defaults = {"repoType": __new__.__defaults__[0], "repoLocation": __new__.__defaults__[1], "repoModule": __new__.__defaults__[2], "repoBranch": __new__.__defaults__[3], "repoTag": __new__.__defaults__[4], "repoSubdir": __new__.__defaults__[5]}  #139 (line in Coconut source)
    __record_syntax__ = True  #156 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('repoKind', 'repoType', 'repoLocation', 'repoModule', 'repoBranch', 'repoTag', 'repoSubdir'))  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def emptySourceRepo(kind: RepoKind) -> SourceRepo:  #159 (line in Coconut source)
    """
    emptySourceRepo :: RepoKind -> SourceRepo
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(SourceRepo)(kind)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptySourceRepo)  #159 (line in Coconut source)


__all__ = [  #166 (line in Coconut source)
    "Bazaar",  #167 (line in Coconut source)
    "classifyRepoKind",  #168 (line in Coconut source)
    "classifyRepoType",  #169 (line in Coconut source)
    "CVS",  #170 (line in Coconut source)
    "Darcs",  #171 (line in Coconut source)
    "emptySourceRepo",  #172 (line in Coconut source)
    "Git",  #173 (line in Coconut source)
    "GnuArch",  #174 (line in Coconut source)
    "KnownRepoType",  #175 (line in Coconut source)
    "KnownRepoType_",  #176 (line in Coconut source)
    "knownRepoTypes",  #177 (line in Coconut source)
    "Mercurial",  #178 (line in Coconut source)
    "Monotone",  #179 (line in Coconut source)
    "OtherRepoType",  #180 (line in Coconut source)
    "Pijul",  #181 (line in Coconut source)
    "RepoHead",  #182 (line in Coconut source)
    "RepoKind",  #183 (line in Coconut source)
    "RepoKindUnknown",  #184 (line in Coconut source)
    "RepoThis",  #185 (line in Coconut source)
    "RepoType",  #186 (line in Coconut source)
    "SourceRepo",  #187 (line in Coconut source)
    "SVN"]  #188 (line in Coconut source)
