#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x99e4dcdd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Hakyll/Web/Template/Internal/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Template.Internal (the hakyll package): templates, and filling them
in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Monad import mapM  #12 (line in Coconut source)
from prelude.Hakyll.Core.Util.File import readText  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import cached  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getResourceBody  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getResourceString  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import loadBody  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import unsafeCompiler  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import withErrorMessage  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #22 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationFailure  #22 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationNoResult  #22 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #22 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerDebugEntries  #22 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTry  #22 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #30 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import fromFilePath  #30 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #30 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import Context  #32 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import ContextField  #32 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import EmptyField  #32 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import ListField  #32 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import missingField  #32 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import StringField  #32 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Call  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Chunk  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Escaped  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Expr  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import For  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Ident  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import If  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import parseTemplateElemsFile  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Partial  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import StringLiteral  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateElement  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import templateElems  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateExpr  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateKey  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimL  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimR  #40 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Trim import trim  #58 (line in Coconut source)


class Template(_coconut.NamedTuple("Template", [("tplElements", '_coconut.typing.Sequence[TemplateElement]'), ("tplOrigin", 'str')])):  #61 (line in Coconut source)
    """
    data Template = Template {tplElements :: [TemplateElement], tplOrigin :: FilePath}
    -- where it's from is for error messages
    """  #65 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('tplElements', 'tplOrigin')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        tplElements: _coconut.typing.Sequence[TemplateElement]  #61 (line in Coconut source)
        tplOrigin: str  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tplElements, tplOrigin,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __write__(self, path: str) -> IO[Unit]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: ())  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tplElements', 'tplOrigin'))  #67 (line in Coconut source)

def template(origin: str, elements: _coconut.typing.Sequence[TemplateElement]) -> Template:  #70 (line in Coconut source)
    """
    template :: FilePath -> [TemplateElement] -> Template
    """  #73 (line in Coconut source)
    return Template(trim(elements), origin)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(template)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def readTemplate(text: str) -> Template:  #77 (line in Coconut source)
    """
    readTemplate :: String -> Template
    """  #80 (line in Coconut source)
    _coconut_case_match_to_0 = parseTemplateElemsFile("{literal}", text)  #81 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #82 (line in Coconut source)
        _coconut_match_set_name_elements = _coconut.unmatched  #82 (line in Coconut source)
        elements = _coconut.unmatched  #82 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #82 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #82 (line in Coconut source)
            _coconut_match_set_name_elements = _coconut_match_temp_0[0]  #82 (line in Coconut source)
            _coconut_case_match_check_0 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_0:  #82 (line in Coconut source)
        elements = _coconut_match_set_name_elements  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
        return _coconut_tail_call_of(template)("{literal}", elements)  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #84 (line in Coconut source)
            message = _coconut.unmatched  #84 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #84 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_0:  #84 (line in Coconut source)
            message = _coconut_match_set_name_message  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            raise ValueError(message)  #85 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #81 (line in Coconut source)
                _coconut.match_already_handled()  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #81 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTemplate)  #77 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _compiled(name: Identifier, text: str) -> Compiler[Template]:  #88 (line in Coconut source)
    return _coconut_tail_call_of((either))(  #89 (line in Coconut source)
        Compiler.__fail__, _coconut_base_compose(_coconut_partial(template, show(name)), (Compiler.__pure__, 0, False)),  #90 (line in Coconut source)
        parseTemplateElemsFile(show(name), text))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled)  #88 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def compileTemplateItem(item: Item[str]) -> Compiler[Template]:  #94 (line in Coconut source)
    """
    compileTemplateItem :: Item String -> Compiler Template
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_compiled)(item.itemIdentifier, item.itemBody)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileTemplateItem)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _compiled_item(item: Item[str]) -> Compiler[Item[Template]]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(compileTemplateItem(item).__fmap__)(lambda found: Item(item.itemIdentifier, found))  #102 (line in Coconut source)


#: templateBodyCompiler :: Compiler (Item Template)
#: -- the file with the item's name, without its metadata
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled_item)  #101 (line in Coconut source)


templateBodyCompiler: Compiler[Item[Template]] = cached(  #107 (line in Coconut source)
    "Hakyll.Web.Template.templateBodyCompiler", getResourceBody.__bind__(_compiled_item))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: templateCompiler :: Compiler (Item Template)
templateCompiler: Compiler[Item[Template]] = cached(  #112 (line in Coconut source)
    "Hakyll.Web.Template.templateCompiler", getResourceString.__bind__(_compiled_item))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def applyTemplate(  #117 (line in Coconut source)
    tpl: Template,  #118 (line in Coconut source)
    context: Context[_coconut_typevar_A_0],  #119 (line in Coconut source)
    item: Item[_coconut_typevar_A_0]  #120 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #121 (line in Coconut source)
    """
    applyTemplate :: Template -> Context a -> Item a -> Compiler (Item String)
    """  #124 (line in Coconut source)
    _coconut_where_name_0 = show(item.itemIdentifier)  #136 (line in Coconut source)


    return _coconut_tail_call_of(_filled(tpl.tplElements, context, item).__catchError__(  #125 (line in Coconut source)
        lambda errors: Compiler.__fail__(  #126 (line in Coconut source)
            "Hakyll.Web.Template.applyTemplate: Failed to "  #127 (line in Coconut source)
            + (  #128 (line in Coconut source)
                f"interpolate template in item {_coconut_where_name_0}" if tpl.tplOrigin ==  #129 (line in Coconut source)
                _coconut_where_name_0 else f"apply template {tpl.tplOrigin} to item {_coconut_where_name_0}")  #130 (line in Coconut source)
            + ":\n"  #132 (line in Coconut source)
            + ",\n".join(errors))  #133 (line in Coconut source)
        ).__fmap__)(lambda body: Item(item.itemIdentifier, body))  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTemplate)  #117 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _filled(  #139 (line in Coconut source)
    elements: _coconut.typing.Sequence[TemplateElement],  #140 (line in Coconut source)
    context: Context[T.Any],  #141 (line in Coconut source)
    item: Item[T.Any]  #142 (line in Coconut source)
    ) -> Compiler[str]:  #143 (line in Coconut source)
    return _coconut_tail_call_of(asCompiler(mapM(_coconut_complex_partial(_element, {1: context, 2: item}, 3, ()), elements)).__fmap__)("".join)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _expected(wanted: str, found: str, what: str) -> Compiler[T.Any]:  #147 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__fail__)(  #147 (line in Coconut source)
        f"Hakyll.Web.Template.applyTemplate: expected {wanted} but got {found} for {what}")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #147 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _element(element: TemplateElement, context: Context[T.Any], item: Item[T.Any]) -> Compiler[str]:  #152 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Escaped, 'Escaped', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Expr, 'Expr', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, For, 'For', 3)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        if _coconut.isinstance(element, Chunk):  #158 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(element))[0]  #158 (line in Coconut source)
            return Compiler.__pure__(text)  #158 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Escaped, _coconut.typing.cast(Escaped, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(element, _coconut_case_instance_0):  #159 (line in Coconut source)
            return Compiler.__pure__("$")  #159 (line in Coconut source)
        if _coconut.isinstance(element, Expr):  #160 (line in Coconut source)
            expr = _coconut.data_fields_tuple(_coconut.fields_of(Expr)(element))[0]  #160 (line in Coconut source)
            return withErrorMessage(  #160 (line in Coconut source)
                f"In expr '${show(expr)}$'",  #161 (line in Coconut source)
                _text_of(f"expr '${show(expr)}$'", expr, context, item))  #162 (line in Coconut source)
        if _coconut.isinstance(element, If):  #164 (line in Coconut source)
            condition = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[0]  #164 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[1]  #164 (line in Coconut source)
            otherwise = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[2]  #164 (line in Coconut source)
            return compilerTry(_value_of(condition, context, item)).__bind__(_coconut_lambda_partial(either,  #165 (line in Coconut source)
                lambda errors: _tell_failure(condition, errors).__bind__(lambda _: (maybe)(  #166 (line in Coconut source)
                    Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), otherwise)),  #167 (line in Coconut source)
                lambda _: _filled(_coconut_case_body_0, context, item)))  #169 (line in Coconut source)
        if _coconut.isinstance(element, For):  #171 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[0]  #171 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[1]  #171 (line in Coconut source)
            separator = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[2]  #171 (line in Coconut source)
            return withErrorMessage(  #171 (line in Coconut source)
                f"In expr '$for({show(items)})$'", _value_of(items, context, item)  #172 (line in Coconut source)
                ).__bind__(_coconut_partial(_each, show(items), _coconut_case_body_1, separator, context, item))  #173 (line in Coconut source)
        if _coconut.isinstance(element, Partial):  #174 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(Partial)(element))[0]  #174 (line in Coconut source)
            return withErrorMessage(  #174 (line in Coconut source)
                f"In expr '$partial({show(path)})$'",  #175 (line in Coconut source)
                _text_of(f"partial expr '{show(path)}'", path, context, item).__bind__(  #176 (line in Coconut source)
                    lambda found: withErrorMessage(  #177 (line in Coconut source)
                        f"In inclusion of '$partial({show(path)})$'",  #178 (line in Coconut source)
                        loadBody(fromFilePath(found)).__bind__(  #179 (line in Coconut source)
                            lambda tpl: applyTemplate(tpl, context, item).__fmap__(((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody")))))))  #180 (line in Coconut source)
        return Compiler.__fail__(  #185 (line in Coconut source)
            "Hakyll.Web.Template.applyTemplate: template not fully trimmed.")  #186 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('1 element, context, item', {"element": 'TemplateElement', "context": 'Context[T.Any]', "item": 'Item[T.Any]', "return": 'Compiler[str]'})  #152 (line in Coconut source)
    def _element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 3:  #158 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Chunk if TYPE_CHECKING or _coconut_type(Chunk) is _coconut_type else _coconut_checkable(Chunk)):  #158 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Chunk, 'Chunk', 1, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                text = _coconut_match_set_name_text  #158 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(text)  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 3:  #159 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Escaped if TYPE_CHECKING or _coconut_type(Escaped) is _coconut_type else _coconut_checkable(Escaped)):  #159 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Escaped, 'Escaped', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Escaped, 'Escaped', 0, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)("$")  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #160 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Expr if TYPE_CHECKING or _coconut_type(Expr) is _coconut_type else _coconut_checkable(Expr)):  #160 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, Expr, 'Expr', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_7  #160 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_8  #160 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_expr = _coconut_match_temp_9[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #160 (line in Coconut source)
                        _coconut_match_check_0 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Expr, 'Expr', 1, ())  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #160 (line in Coconut source)
                context = _coconut_match_set_name_context  #160 (line in Coconut source)
                item = _coconut_match_set_name_item  #160 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage)(  #160 (line in Coconut source)
                    f"In expr '${show(expr)}$'",  #161 (line in Coconut source)
                    _text_of(f"expr '${show(expr)}$'", expr, context, item))  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #164 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, If if TYPE_CHECKING or _coconut_type(If) is _coconut_type else _coconut_checkable(If)):  #164 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_10, If, 'If', 3)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_11  #164 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_12  #164 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_13[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_13[1]  #164 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_13[2]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #164 (line in Coconut source)
                        _coconut_match_check_0 = None  #164 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, If, 'If', 3, ())  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #164 (line in Coconut source)
                body = _coconut_match_set_name_body  #164 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #164 (line in Coconut source)
                context = _coconut_match_set_name_context  #164 (line in Coconut source)
                item = _coconut_match_set_name_item  #164 (line in Coconut source)

                return _coconut_tail_call_of(compilerTry(_value_of(condition, context, item)).__bind__)(_coconut_lambda_partial(either,  #165 (line in Coconut source)
                    lambda errors: _tell_failure(condition, errors).__bind__(lambda _: (maybe)(  #166 (line in Coconut source)
                        Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), otherwise)),  #167 (line in Coconut source)
                    lambda _: _filled(body, context, item)))  #169 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #171 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, For if TYPE_CHECKING or _coconut_type(For) is _coconut_type else _coconut_checkable(For)):  #171 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_14, For, 'For', 3)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_15  #171 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_16  #171 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_17[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_17[1]  #171 (line in Coconut source)
                        _coconut_match_set_name_separator = _coconut_match_temp_17[2]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #171 (line in Coconut source)
                        _coconut_match_check_0 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, For, 'For', 3, ())  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                items = _coconut_match_set_name_items  #171 (line in Coconut source)
                body = _coconut_match_set_name_body  #171 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #171 (line in Coconut source)
                context = _coconut_match_set_name_context  #171 (line in Coconut source)
                item = _coconut_match_set_name_item  #171 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage(  #171 (line in Coconut source)
                    f"In expr '$for({show(items)})$'", _value_of(items, context, item)  #172 (line in Coconut source)
                    ).__bind__)(_coconut_partial(_each, show(items), body, separator, context, item))  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #174 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #174 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_19  #174 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_20  #174 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_21[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #174 (line in Coconut source)
                        _coconut_match_check_0 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Partial, 'Partial', 1, ())  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                path = _coconut_match_set_name_path  #174 (line in Coconut source)
                context = _coconut_match_set_name_context  #174 (line in Coconut source)
                item = _coconut_match_set_name_item  #174 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage)(  #174 (line in Coconut source)
                    f"In expr '$partial({show(path)})$'",  #175 (line in Coconut source)
                    _text_of(f"partial expr '{show(path)}'", path, context, item).__bind__(  #176 (line in Coconut source)
                        lambda found: withErrorMessage(  #177 (line in Coconut source)
                            f"In inclusion of '$partial({show(path)})$'",  #178 (line in Coconut source)
                            loadBody(fromFilePath(found)).__bind__(  #179 (line in Coconut source)
                                lambda tpl: applyTemplate(tpl, context, item).__fmap__(((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody")))))))  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 3:  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__fail__)(  #185 (line in Coconut source)
                    "Hakyll.Web.Template.applyTemplate: template not fully trimmed.")  #186 (line in Coconut source)



        if not _coconut_match_check_0:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #152 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def _tell_failure(condition: TemplateExpr, errors: T.Any) -> Compiler[Unit]:  #190 (line in Coconut source)
        """Why an if's condition isn't true, unless that's only that there's no such field."""  #190 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #190 (line in Coconut source)
            if _coconut.isinstance(errors, _coconut.unhandled_data_type(CompilationNoResult, 1)[0] or CompilationNoResult) or _coconut.isinstance(errors, _coconut.unhandled_data_type(CompilationFailure, 1)[0] or CompilationFailure):  #190 (line in Coconut source)
                pass  #190 (line in Coconut source)
            else:  #190 (line in Coconut source)
                _coconut.match_must_be_total(errors)  #190 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, CompilationFailure, 'CompilationFailure', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationNoResult):  #193 (line in Coconut source)
            return Compiler.__pure__(())  #193 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationFailure):  #194 (line in Coconut source)
            messages = _coconut.data_fields_tuple(_coconut.fields_of(CompilationFailure)(errors))[0]  #194 (line in Coconut source)
            return compilerDebugEntries(  #194 (line in Coconut source)
                "Hakyll.Web.Template.applyTemplate: [ERROR] in 'if' condition on expr "  #195 (line in Coconut source)
                + f"'{show(condition)}':",  #196 (line in Coconut source)
                messages)  #197 (line in Coconut source)


        raise _coconut.NotImplementedError  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('2 condition, errors', {"condition": 'TemplateExpr', "errors": 'T.Any', "return": 'Compiler[Unit]'})  #190 (line in Coconut source)
    def _tell_failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
        """Why an if's condition isn't true, unless that's only that there's no such field."""  #190 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        if not _coconut_match_check_1:  #193 (line in Coconut source)
            if _coconut_match_args_len == 2:  #193 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, CompilationNoResult if TYPE_CHECKING or _coconut_type(CompilationNoResult) is _coconut_type else _coconut_checkable(CompilationNoResult)):  #193 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #193 (line in Coconut source)
                        _coconut_match_check_1 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, CompilationNoResult, 'CompilationNoResult', 1, ())  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(())  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("condition" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_condition = _coconut_match_args[0]  #194 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, CompilationFailure if TYPE_CHECKING or _coconut_type(CompilationFailure) is _coconut_type else _coconut_checkable(CompilationFailure)):  #194 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, CompilationFailure, 'CompilationFailure', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_25[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_1 = True  #194 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #194 (line in Coconut source)
                        _coconut_match_check_1 = None  #194 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, CompilationFailure, 'CompilationFailure', 1, ())  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #194 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #194 (line in Coconut source)

                return _coconut_tail_call_of(compilerDebugEntries)(  #194 (line in Coconut source)
                    "Hakyll.Web.Template.applyTemplate: [ERROR] in 'if' condition on expr "  #195 (line in Coconut source)
                    + f"'{show(condition)}':",  #196 (line in Coconut source)
                    messages)  #197 (line in Coconut source)



        if not _coconut_match_check_1:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tell_failure', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #190 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _each(name: str, body: _coconut.typing.Sequence[TemplateElement], separator: Maybe[_coconut.typing.Sequence[TemplateElement]], context: Context[T.Any], item: Item[T.Any], value: ContextField) -> Compiler[str]:  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(EmptyField, 0)[0] or EmptyField) or _coconut.isinstance(value, _coconut.unhandled_data_type(StringField, 1)[0] or StringField) or _coconut.isinstance(value, _coconut.unhandled_data_type(ListField, 2)[0] or ListField):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(value)  #201 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EmptyField, _coconut.typing.cast(EmptyField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_1):  #210 (line in Coconut source)
            return _expected(  #210 (line in Coconut source)
                "list", "boolean", f"loop expr '{name}'")  #211 (line in Coconut source)
        if _coconut.isinstance(value, StringField):  #213 (line in Coconut source)
            return _expected(  #213 (line in Coconut source)
                "list", "string", f"loop expr '{name}'")  #214 (line in Coconut source)
        if _coconut.isinstance(value, ListField):  #222 (line in Coconut source)
            inner = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(value))[0]  #222 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(value))[1]  #222 (line in Coconut source)
            return withErrorMessage(  #223 (line in Coconut source)
                f"In loop context of '$for({name})$'",  #224 (line in Coconut source)
                ((maybe)(Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), separator)).__bind__(  #225 (line in Coconut source)
                    lambda between: asCompiler(mapM(_coconut_partial(_filled, body, inner), items)).__fmap__(  #226 (line in Coconut source)
                        between.join)))  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('6 name, body, separator, context, item, value', {"name": 'str', "body": '_coconut.typing.Sequence[TemplateElement]', "separator": 'Maybe[_coconut.typing.Sequence[TemplateElement]]', "context": 'Context[T.Any]', "item": 'Item[T.Any]', "value": 'ContextField', "return": 'Compiler[str]'})  #201 (line in Coconut source)
    def _each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_2:  #210 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("name" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[5]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, EmptyField if TYPE_CHECKING or _coconut_type(EmptyField) is _coconut_type else _coconut_checkable(EmptyField)):  #210 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_2 = True  #210 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #210 (line in Coconut source)
                        _coconut_match_check_2 = None  #210 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, EmptyField, 'EmptyField', 0, ())  #210 (line in Coconut source)
            if _coconut_match_check_2:  #210 (line in Coconut source)
                name = _coconut_match_set_name_name  #210 (line in Coconut source)

                return _coconut_tail_call_of(_expected)(  #210 (line in Coconut source)
                    "list", "boolean", f"loop expr '{name}'")  #211 (line in Coconut source)

        if not _coconut_match_check_2:  #213 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("name" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[5]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, StringField if TYPE_CHECKING or _coconut_type(StringField) is _coconut_type else _coconut_checkable(StringField)):  #213 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_2 = True  #213 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #213 (line in Coconut source)
                        _coconut_match_check_2 = None  #213 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_28, StringField, 'StringField', 1, ())  #213 (line in Coconut source)
            if _coconut_match_check_2:  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)

                return _coconut_tail_call_of(_expected)(  #213 (line in Coconut source)
                    "list", "string", f"loop expr '{name}'")  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #216 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("name" not in _coconut_match_kwargs) and ("body" not in _coconut_match_kwargs) and ("separator" not in _coconut_match_kwargs) and ("context" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_args[1]  #216 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_match_args[2]  #216 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[3]  #216 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[4]  #216 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[5]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30,  #216 (line in Coconut source)
                    ListField if TYPE_CHECKING or _coconut_type(ListField) is _coconut_type else _coconut_checkable(ListField)):  #222 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_31[0]  #216 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_31[1]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_2 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #216 (line in Coconut source)
                        _coconut_match_check_2 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, ListField, 'ListField', 2, ())  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)
                name = _coconut_match_set_name_name  #216 (line in Coconut source)
                body = _coconut_match_set_name_body  #216 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #216 (line in Coconut source)
                context = _coconut_match_set_name_context  #216 (line in Coconut source)
                item = _coconut_match_set_name_item  #216 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #216 (line in Coconut source)
                items = _coconut_match_set_name_items  #216 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage)(  #223 (line in Coconut source)
                    f"In loop context of '$for({name})$'",  #224 (line in Coconut source)
                    ((maybe)(Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), separator)).__bind__(  #225 (line in Coconut source)
                        lambda between: asCompiler(mapM(_coconut_partial(_filled, body, inner), items)).__fmap__(  #226 (line in Coconut source)
                            between.join)))  #227 (line in Coconut source)



        if not _coconut_match_check_2:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _each', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #201 (line in Coconut source)




if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _value_of(expr: TemplateExpr, context: Context[T.Any], item: Item[T.Any]) -> Compiler[ContextField]:  #233 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #233 (line in Coconut source)
            if _coconut.isinstance(expr, _coconut.unhandled_data_type(StringLiteral, 1)[0] or StringLiteral) or _coconut.isinstance(expr, _coconut.unhandled_data_type(Ident, 1)[0] or Ident) or _coconut.isinstance(expr, _coconut.unhandled_data_type(Call, 2)[0] or Call):  #233 (line in Coconut source)
                pass  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(expr)  #233 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, StringLiteral, 'StringLiteral', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Ident, 'Ident', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Call, 'Call', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut.isinstance(expr, StringLiteral):  #239 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(StringLiteral)(expr))[0]  #239 (line in Coconut source)
            return Compiler.__pure__(StringField(text))  #239 (line in Coconut source)
        if _coconut.isinstance(expr, Ident):  #240 (line in Coconut source)
            _coconut_case_key_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ident)(expr))[0]  #240 (line in Coconut source)
            return _field_of(_coconut_case_key_0, [], context, item)  #240 (line in Coconut source)
        if _coconut.isinstance(expr, Call):  #241 (line in Coconut source)
            _coconut_case_key_1 = _coconut.data_fields_tuple(_coconut.fields_of(Call)(expr))[0]  #241 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Call)(expr))[1]  #241 (line in Coconut source)
            return asCompiler(mapM(  #241 (line in Coconut source)
                lambda arg: _text_of(f"argument '{show(arg)}'", arg, context, item), args  #242 (line in Coconut source)
                )).__bind__(lambda texts: _field_of(_coconut_case_key_1, list(texts), context, item))  #243 (line in Coconut source)


        raise _coconut.NotImplementedError  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('1 expr, context, item', {"expr": 'TemplateExpr', "context": 'Context[T.Any]', "item": 'Item[T.Any]', "return": 'Compiler[ContextField]'})  #233 (line in Coconut source)
    def _value_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_3:  #239 (line in Coconut source)
            if _coconut_match_args_len == 3:  #239 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, StringLiteral if TYPE_CHECKING or _coconut_type(StringLiteral) is _coconut_type else _coconut_checkable(StringLiteral)):  #239 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, StringLiteral, 'StringLiteral', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_33[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_3 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #239 (line in Coconut source)
                        _coconut_match_check_3 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, StringLiteral, 'StringLiteral', 1, ())  #239 (line in Coconut source)
            if _coconut_match_check_3:  #239 (line in Coconut source)
                text = _coconut_match_set_name_text  #239 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(StringField(text))  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #240 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Ident if TYPE_CHECKING or _coconut_type(Ident) is _coconut_type else _coconut_checkable(Ident)):  #240 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_34, Ident, 'Ident', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_35  #240 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_36  #240 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_37[0]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_3 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #240 (line in Coconut source)
                        _coconut_match_check_3 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, Ident, 'Ident', 1, ())  #240 (line in Coconut source)
            if _coconut_match_check_3:  #240 (line in Coconut source)
                key = _coconut_match_set_name_key  #240 (line in Coconut source)
                context = _coconut_match_set_name_context  #240 (line in Coconut source)
                item = _coconut_match_set_name_item  #240 (line in Coconut source)

                return _coconut_tail_call_of(_field_of)(key, [], context, item)  #240 (line in Coconut source)

        if not _coconut_match_check_3:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #241 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Call if TYPE_CHECKING or _coconut_type(Call) is _coconut_type else _coconut_checkable(Call)):  #241 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_38, Call, 'Call', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_39  #241 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_40  #241 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_41[0]  #241 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_41[1]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_3 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #241 (line in Coconut source)
                        _coconut_match_check_3 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, Call, 'Call', 2, ())  #241 (line in Coconut source)
            if _coconut_match_check_3:  #241 (line in Coconut source)
                key = _coconut_match_set_name_key  #241 (line in Coconut source)
                args = _coconut_match_set_name_args  #241 (line in Coconut source)
                context = _coconut_match_set_name_context  #241 (line in Coconut source)
                item = _coconut_match_set_name_item  #241 (line in Coconut source)

                return _coconut_tail_call_of(asCompiler(mapM(  #241 (line in Coconut source)
                    lambda arg: _text_of(f"argument '{show(arg)}'", arg, context, item), args  #242 (line in Coconut source)
                    )).__bind__)(lambda texts: _field_of(key, list(texts), context, item))  #243 (line in Coconut source)



        if not _coconut_match_check_3:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #233 (line in Coconut source)




@_coconut_tco  #246 (line in Coconut source)
def _field_of(  #246 (line in Coconut source)
    key: TemplateKey,  #247 (line in Coconut source)
    args: _coconut.typing.Sequence[str],  #248 (line in Coconut source)
    context: Context[T.Any],  #249 (line in Coconut source)
    item: Item[T.Any]  #250 (line in Coconut source)
    ) -> Compiler[ContextField]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(asCompiler)(  #251 (line in Coconut source)
        context.__mappend__(missingField).unContext(key, args, item))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_of)  #246 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _text_of(  #256 (line in Coconut source)
    what: str,  #257 (line in Coconut source)
    expr: TemplateExpr,  #258 (line in Coconut source)
    context: Context[T.Any],  #259 (line in Coconut source)
    item: Item[T.Any]  #260 (line in Coconut source)
    ) -> Compiler[str]:  #261 (line in Coconut source)
    return _coconut_tail_call_of(_value_of(expr, context, item).__bind__)(_coconut_partial(_as_text, what))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #256 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _as_text(what: str, value: ContextField) -> Compiler[str]:  #265 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #265 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(StringField, 1)[0] or StringField) or _coconut.isinstance(value, _coconut.unhandled_data_type(EmptyField, 0)[0] or EmptyField) or _coconut.isinstance(value, _coconut.unhandled_data_type(ListField, 2)[0] or ListField):  #265 (line in Coconut source)
                pass  #265 (line in Coconut source)
            else:  #265 (line in Coconut source)
                _coconut.match_must_be_total(value)  #265 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        if _coconut.isinstance(value, StringField):  #267 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(StringField)(value))[0]  #267 (line in Coconut source)
            return Compiler.__pure__(text)  #267 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EmptyField, _coconut.typing.cast(EmptyField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_2):  #268 (line in Coconut source)
            return _expected("string", "boolean", what)  #268 (line in Coconut source)
        if _coconut.isinstance(value, ListField):  #269 (line in Coconut source)
            return _expected("string", "list", what)  #269 (line in Coconut source)


        raise _coconut.NotImplementedError  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('2 what, value', {"what": 'str', "value": 'ContextField', "return": 'Compiler[str]'})  #265 (line in Coconut source)
    def _as_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if _coconut_match_args_len == 2:  #267 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, StringField if TYPE_CHECKING or _coconut_type(StringField) is _coconut_type else _coconut_checkable(StringField)):  #267 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_43[0]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_4 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #267 (line in Coconut source)
                        _coconut_match_check_4 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_42, StringField, 'StringField', 1, ())  #267 (line in Coconut source)
            if _coconut_match_check_4:  #267 (line in Coconut source)
                text = _coconut_match_set_name_text  #267 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(text)  #267 (line in Coconut source)

        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("what" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, EmptyField if TYPE_CHECKING or _coconut_type(EmptyField) is _coconut_type else _coconut_checkable(EmptyField)):  #268 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #268 (line in Coconut source)
                        _coconut_match_check_4 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_44, EmptyField, 'EmptyField', 0, ())  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)
                what = _coconut_match_set_name_what  #268 (line in Coconut source)

                return _coconut_tail_call_of(_expected)("string", "boolean", what)  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("what" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, ListField if TYPE_CHECKING or _coconut_type(ListField) is _coconut_type else _coconut_checkable(ListField)):  #269 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #269 (line in Coconut source)
                        _coconut_match_check_4 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_46, ListField, 'ListField', 2, ())  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                what = _coconut_match_set_name_what  #269 (line in Coconut source)

                return _coconut_tail_call_of(_expected)("string", "list", what)  #269 (line in Coconut source)



        if not _coconut_match_check_4:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #265 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #273 (line in Coconut source)

@do  #272 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
async def loadAndApplyTemplate(  #273 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str],  #274 (line in Coconut source)
    context: Context[_coconut_typevar_A_1],  #275 (line in Coconut source)
    item: Item[_coconut_typevar_A_1]  #276 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #277 (line in Coconut source)
    """
    loadAndApplyTemplate :: Identifier -> Context a -> Item a -> Compiler (Item String)
    -- with a template that's an item, which templateBodyCompiler makes
    """  #281 (line in Coconut source)
    tpl = await loadBody(asIdentifier(name), Template)  #282 (line in Coconut source)
    return applyTemplate(tpl, context, item)  #283 (line in Coconut source)



@_coconut_tco  #286 (line in Coconut source)
def applyAsTemplate(context: Context[str], item: Item[str]) -> Compiler[Item[str]]:  #286 (line in Coconut source)
    """
    applyAsTemplate :: Context String -> Item String -> Compiler (Item String)
    -- fills in an item that's a template itself
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(compileTemplateItem(item).__bind__)(lambda tpl: applyTemplate(tpl, context, item))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAsTemplate)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def unsafeReadTemplateFile(path: str) -> Compiler[Template]:  #294 (line in Coconut source)
    """
    unsafeReadTemplateFile :: FilePath -> Compiler Template
    -- from anywhere, without noticing if it changes
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(unsafeCompiler(readText(path)).__bind__)(_coconut_partial(_compiled, fromFilePath(path)))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeReadTemplateFile)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def embedTemplate(path: str) -> Template:  #302 (line in Coconut source)
    """
    embedTemplate :: FilePath -> Q Exp
    -- a template from a file, which is read when this is called
    """  #306 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #307 (line in Coconut source)
        text = file.read()  #308 (line in Coconut source)
    _coconut_case_match_to_1 = parseTemplateElemsFile(path, text)  #309 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #310 (line in Coconut source)
    if TYPE_CHECKING:  #310 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #310 (line in Coconut source)
        _coconut_match_set_name_elements = _coconut.unmatched  #310 (line in Coconut source)
        elements = _coconut.unmatched  #310 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #310 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        if _coconut_match_temp_48 is not None:  #310 (line in Coconut source)
            _coconut_match_set_name_elements = _coconut_match_temp_48[0]  #310 (line in Coconut source)
            _coconut_case_match_check_1 = True  #310 (line in Coconut source)
    if _coconut_case_match_check_1:  #310 (line in Coconut source)
        elements = _coconut_match_set_name_elements  #310 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #310 (line in Coconut source)
        return _coconut_tail_call_of(template)(path, elements)  #311 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #312 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #312 (line in Coconut source)
            message = _coconut.unmatched  #312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #312 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #312 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_49[0]  #312 (line in Coconut source)
                _coconut_case_match_check_1 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_1:  #312 (line in Coconut source)
            message = _coconut_match_set_name_message  #312 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #312 (line in Coconut source)
            raise ValueError(message)  #313 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #309 (line in Coconut source)
        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #309 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #309 (line in Coconut source)
                _coconut.match_already_handled()  #309 (line in Coconut source)
            else:  #309 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #309 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedTemplate)  #302 (line in Coconut source)


__all__ = [  #316 (line in Coconut source)
    "Call",  #317 (line in Coconut source)
    "Chunk",  #318 (line in Coconut source)
    "Escaped",  #319 (line in Coconut source)
    "Expr",  #320 (line in Coconut source)
    "For",  #321 (line in Coconut source)
    "Ident",  #322 (line in Coconut source)
    "If",  #323 (line in Coconut source)
    "Partial",  #324 (line in Coconut source)
    "StringLiteral",  #325 (line in Coconut source)
    "TemplateElement",  #326 (line in Coconut source)
    "TemplateExpr",  #327 (line in Coconut source)
    "TemplateKey",  #328 (line in Coconut source)
    "TrimL",  #329 (line in Coconut source)
    "TrimR",  #330 (line in Coconut source)
    "parseTemplateElemsFile",  #331 (line in Coconut source)
    "templateElems",  #332 (line in Coconut source)
    "trim",  #333 (line in Coconut source)
    "Template",  #334 (line in Coconut source)
    "template",  #335 (line in Coconut source)
    "readTemplate",  #336 (line in Coconut source)
    "compileTemplateItem",  #337 (line in Coconut source)
    "templateBodyCompiler",  #338 (line in Coconut source)
    "templateCompiler",  #339 (line in Coconut source)
    "applyTemplate",  #340 (line in Coconut source)
    "loadAndApplyTemplate",  #341 (line in Coconut source)
    "applyAsTemplate",  #342 (line in Coconut source)
    "unsafeReadTemplateFile",  #343 (line in Coconut source)
    "embedTemplate"]  #344 (line in Coconut source)
