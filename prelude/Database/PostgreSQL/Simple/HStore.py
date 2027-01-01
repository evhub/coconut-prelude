#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7e956a91

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/HStore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.HStore: the hstore extension's type, for maps from
text to text. (jsonb, for one of Aeson's Values, can have more in it.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.newtype import Wrapper  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import esc  #14 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ConversionFailed  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Incompatible  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import UnexpectedNull  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import returnError  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import typename  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Action  #18 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Conversion  #18 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Escape  #18 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Field  #18 (line in Coconut source)
from prelude.base.ok import Ok  #19 (line in Coconut source)


class HStoreBuilder(_coconut.NamedTuple("HStoreBuilder", [("parts", '_coconut.typing.Sequence[bytes]')])):  #22 (line in Coconut source)
    """
    data HStoreBuilder
    -- a Monoid of pairs, from hstore(key, value)
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('parts',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        parts: _coconut.typing.Sequence[bytes]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    def __new__(cls, parts: _coconut.typing.Sequence[bytes]=()):  #22 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (parts,))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #22 (line in Coconut source)
        _field_defaults = {"parts": __new__.__defaults__[0]}  #22 (line in Coconut source)

    def __mappend__(self, other: HStoreBuilder) -> HStoreBuilder:  #28 (line in Coconut source)
        return HStoreBuilder((*self.parts, *other.parts))  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __mempty__() -> HStoreBuilder:  #32 (line in Coconut source)
        return HStoreBuilder()  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __toPGField__(self) -> Action:  #34 (line in Coconut source)
        return _coconut_tail_call_of(Escape)(toLazyByteString(self))  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #34 (line in Coconut source)

def toLazyByteString(builder: HStoreBuilder) -> bytes:  #37 (line in Coconut source)
    """
    toLazyByteString :: HStoreBuilder -> ByteString
    """  #40 (line in Coconut source)
    return b",".join(builder.parts)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLazyByteString)  #37 (line in Coconut source)


def hstore(key: str, value: str) -> HStoreBuilder:  #44 (line in Coconut source)
    """
    hstore :: (ToHStoreText a, ToHStoreText b) => a -> b -> HStoreBuilder
    """  #47 (line in Coconut source)
    return HStoreBuilder((b'"' + esc(key.encode()) + b'"=>"' + esc(value.encode()) + b'"',))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hstore)  #44 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    def toHStore(x: T.Any) -> HStoreBuilder:  #51 (line in Coconut source)
        """
    toHStore :: ToHStore a => a -> HStoreBuilder
    -- overridden by the __toHStore__ method
    """  #51 (line in Coconut source)

        _coconut_case_x_0 = x  #57 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toHStore__"):  #57 (line in Coconut source)
            return method(_coconut_case_x_0, "__toHStore__")()  #57 (line in Coconut source)
        if _coconut.isinstance(x, HStoreBuilder):  #58 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #58 (line in Coconut source)
            return _coconut_case_x_1  #58 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #59 (line in Coconut source)
        return noInstance("ToHStore", _coconut_case_x_2)  #59 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_tco  #51 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'HStoreBuilder'})  #51 (line in Coconut source)
    def toHStore(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """
    toHStore :: ToHStore a => a -> HStoreBuilder
    -- overridden by the __toHStore__ method
    """  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                if (defines)(x, "__toHStore__"):  #57 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toHStore__"))()  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_check_0 = False  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, HStoreBuilder):  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return x  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToHStore", x)  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toHStore', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




def _built(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> HStoreBuilder:  #62 (line in Coconut source)
    return HStoreBuilder(  #63 (line in Coconut source)
        tuple((part for key, value in pairs for part in hstore(key, value).parts)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #62 (line in Coconut source)


@deriving(Ord, Read)  #68 (line in Coconut source)
class HStoreList(_coconut.NamedTuple("HStoreList", [("fromHStoreList", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]')]), Wrapper):  #69 (line in Coconut source)
    """
    newtype HStoreList = HStoreList {fromHStoreList :: [(Text, Text)]}
    -- (the database doesn't keep the order)
    """  #73 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('fromHStoreList',)  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        fromHStoreList: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromHStoreList,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #69 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #69 (line in Coconut source)
        __iter_getitem__ = None  #69 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __toHStore__(self) -> HStoreBuilder:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_built)(self.fromHStoreList)  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __toPGField__(self) -> Action:  #76 (line in Coconut source)
        return _coconut_tail_call_of(toHStore(self).__toPGField__)()  #76 (line in Coconut source)


    @staticmethod  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def __fromPGField__(f: Field, value: Maybe[bytes]) -> Conversion[HStoreList]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(_parsed)(f, value)  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromHStoreList',))  #80 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _parsed(f: Field, value: Maybe[bytes]) -> Conversion[HStoreList]:  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #83 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(value)  #83 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if typename(f) != "hstore":  #85 (line in Coconut source)
            return returnError(Incompatible, f, "", HStoreList)  #85 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #86 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #86 (line in Coconut source)
            return returnError(UnexpectedNull, _coconut_case_f_0, "", HStoreList)  #86 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #87 (line in Coconut source)
            _coconut_case_f_1 = _coconut_sentinel  #87 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #87 (line in Coconut source)
            return either(  #87 (line in Coconut source)
                lambda msg: returnError(ConversionFailed, _coconut_case_f_1, msg, HStoreList),  #88 (line in Coconut source)
                Ok,  #89 (line in Coconut source)
                parseHStoreList(text))  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('2 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[HStoreList]'})  #83 (line in Coconut source)
    def _parsed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                f = _coconut_match_set_name_f  #85 (line in Coconut source)
                if typename(f) != "hstore":  #85 (line in Coconut source)

                    return _coconut_tail_call_of(returnError)(Incompatible, f, "", HStoreList)  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_1 = False  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #86 (line in Coconut source)
                        _coconut_match_check_1 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                f = _coconut_match_set_name_f  #86 (line in Coconut source)

                return _coconut_tail_call_of(returnError)(UnexpectedNull, f, "", HStoreList)  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_6[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #87 (line in Coconut source)
                        _coconut_match_check_1 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                f = _coconut_match_set_name_f  #87 (line in Coconut source)
                text = _coconut_match_set_name_text  #87 (line in Coconut source)

                return _coconut_tail_call_of(either)(  #87 (line in Coconut source)
                    lambda msg: returnError(ConversionFailed, f, msg, HStoreList),  #88 (line in Coconut source)
                    Ok,  #89 (line in Coconut source)
                    parseHStoreList(text))  #90 (line in Coconut source)



        if not _coconut_match_check_1:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parsed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #83 (line in Coconut source)




class HStoreMap(_coconut.NamedTuple("HStoreMap", [("fromHStoreMap", 'T.Mapping[str, str]')]), Wrapper):  #94 (line in Coconut source)
    """
    newtype HStoreMap = HStoreMap {fromHStoreMap :: Map Text Text}
    """  #97 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('fromHStoreMap',)  #94 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #94 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #94 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        fromHStoreMap: T.Mapping[str, str]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromHStoreMap,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #94 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #94 (line in Coconut source)
        __iter_getitem__ = None  #94 (line in Coconut source)

    @_coconut_tco  #98 (line in Coconut source)
    def __toHStore__(self) -> HStoreBuilder:  #98 (line in Coconut source)
        return _coconut_tail_call_of(_built)(self.fromHStoreMap.items())  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __toPGField__(self) -> Action:  #100 (line in Coconut source)
        return _coconut_tail_call_of(toHStore(self).__toPGField__)()  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __fromPGField__(f: Field, value: Maybe[bytes]) -> Conversion[HStoreMap]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_parsed(f, value).__fmap__)(lambda xs: HStoreMap(frozendict(xs.fromHStoreList)))  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromHStoreMap',))  #104 (line in Coconut source)

_PAIR = _re.compile(  #107 (line in Coconut source)
    r'\s*"((?:[^"\\]|\\.)*)"\s*=>\s*"((?:[^"\\]|\\.)*)"\s*(?:,(?=\s*")|\Z)', _re.DOTALL)  #108 (line in Coconut source)
_ESCAPED = _re.compile(r"\\(.)", _re.DOTALL)  #110 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def parseHStoreList(text: bytes) -> Either[str, HStoreList]:  #113 (line in Coconut source)
    """
    parseHStoreList :: ByteString -> Either String HStoreList
    -- which can't have a NULL in it
    """  #117 (line in Coconut source)
    shown = text.decode("utf-8", "replace")  #118 (line in Coconut source)
    pairs = [*_PAIR.finditer(shown),]  #119 (line in Coconut source)
    if sum((len(pair[0]) for pair in pairs)) != len(  #120 (line in Coconut source)
        shown.rstrip() if not pairs else shown):  #121 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"not an hstore of text: {shown[:60]!r}")  #123 (line in Coconut source)
    unescaped = _coconut_partial(_ESCAPED.sub, r"\1")  #124 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #125 (line in Coconut source)
        HStoreList([(unescaped(pair[1]), unescaped(pair[2])) for pair in pairs]))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHStoreList)  #113 (line in Coconut source)


__all__ = [  #130 (line in Coconut source)
    "HStoreBuilder",  #131 (line in Coconut source)
    "toLazyByteString",  #132 (line in Coconut source)
    "hstore",  #133 (line in Coconut source)
    "toHStore",  #134 (line in Coconut source)
    "HStoreList",  #135 (line in Coconut source)
    "HStoreMap",  #136 (line in Coconut source)
    "parseHStoreList"]  #137 (line in Coconut source)
